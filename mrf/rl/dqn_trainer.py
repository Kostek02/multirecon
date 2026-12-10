"""Deep Q-Network training — separate from eval-time ``DQNStrategy``."""

from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from envs.action import valid_actions
from envs.multirecon_env import MultiReconEnv
from mrf.config import load_scenario_by_id
from mrf.logging.provenance import collect_provenance, file_sha256, repo_relative_path
from mrf.rl.config import TrainingConfig, load_training_config
from mrf.rl.dqn_agent import DQNAgent
from mrf.rl.dqn_checkpoint import save_dqn_checkpoint
from mrf.rl.replay_buffer import ReplayBuffer


@dataclass
class DQNTrainingResult:
    training_id: str
    checkpoint_path: Path
    episodes: int
    buffer_size: int
    final_loss: float | None


def _epsilon_for_episode(config: TrainingConfig, episode_index: int) -> float:
    if config.epsilon_decay_episodes <= 0:
        return config.epsilon_end
    progress = min(episode_index / config.epsilon_decay_episodes, 1.0)
    return config.epsilon_start + (config.epsilon_end - config.epsilon_start) * progress


def _training_curve_csv_path(config: TrainingConfig) -> Path:
    stem = config.checkpoint_out.stem
    return config.checkpoint_out.parent / f"{stem}_training_curve.csv"


def _append_training_curve_csv(config: TrainingConfig, row: dict[str, Any]) -> None:
    import csv

    path = _training_curve_csv_path(config)
    if row.get("episode") == 1 and path.is_file():
        path.unlink()
    write_header = not path.is_file()
    fieldnames = list(row.keys())
    with path.open("a", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        if write_header:
            writer.writeheader()
        writer.writerow(row)


def train_dqn(config: TrainingConfig, *, log_every: int = 0) -> DQNTrainingResult:
    """Train a DQN policy offline and write a v2 checkpoint."""
    rng = random.Random(config.seed)
    scenario = load_scenario_by_id(config.scenario_id)
    agent = DQNAgent(
        scenario,
        observation_encoder=config.observation_encoder,
        hidden_dim=int(config.hyperparameters.get("hidden_dim", 128)),
        gamma=float(config.hyperparameters.get("gamma", config.gamma)),
        learning_rate=float(config.hyperparameters.get("learning_rate", 1e-3)),
        target_sync_every=int(config.hyperparameters.get("target_sync_every", 100)),
        double_dqn=bool(config.hyperparameters.get("double_dqn", False)),
    )
    buffer = ReplayBuffer(capacity=int(config.hyperparameters.get("buffer_size", 10_000)))
    batch_size = int(config.hyperparameters.get("batch_size", 32))
    min_buffer = int(config.hyperparameters.get("min_buffer_size", batch_size))
    train_steps_per_episode = int(config.hyperparameters.get("train_steps_per_episode", 1))
    tensorboard = bool(config.hyperparameters.get("tensorboard", False))
    tb_writer = None
    if tensorboard:
        try:
            from torch.utils.tensorboard import SummaryWriter

            tb_writer = SummaryWriter(log_dir=str(config.checkpoint_out.parent / "tb"))
        except ImportError:
            tb_writer = None

    final_loss: float | None = None
    curve_path = config.checkpoint_out.parent / f"{config.checkpoint_out.stem}_training_curve.jsonl"
    if curve_path.is_file():
        curve_path.unlink()

    for episode_index in range(config.episodes):
        epsilon = _epsilon_for_episode(config, episode_index)
        log_runs = log_every > 0 and (episode_index + 1) % log_every == 0
        episode_reward = 0.0
        episode_steps = 0
        episode_losses: list[float] = []
        episode_grad_norms: list[float] = []

        env = MultiReconEnv(
            scenario_id=config.scenario_id,
            log_runs=log_runs,
            strategy="dqn",
            seed=config.seed + episode_index,
            backend_mode=config.backend_mode,
            log_annotations={"training_id": config.id, "training_episode": episode_index + 1},
            observation_encoder=config.observation_encoder,
        )
        try:
            result = env.reset()
            while not result.terminated and not result.truncated:
                assert env.state is not None
                candidates = valid_actions(env.state, env.scenario)
                action = agent.select_action(result.observation, candidates, epsilon, rng)
                prev_obs = result.observation
                result = env.step(action)
                if result.metadata.get("invalid"):
                    continue

                done = result.terminated or result.truncated
                assert env.state is not None
                transition = agent.build_transition(
                    prev_obs,
                    action,
                    result.reward,
                    result.observation,
                    env.state,
                    done=done,
                )
                buffer.push(transition)
                episode_reward += result.reward
                episode_steps += 1

                if len(buffer) >= min_buffer:
                    for _ in range(train_steps_per_episode):
                        loss = agent.learn(buffer, batch_size)
                        if loss is not None:
                            episode_losses.append(loss)
                            final_loss = loss
                            gn = getattr(agent, "_last_grad_norm", None)
                            if gn is not None:
                                episode_grad_norms.append(float(gn))
        finally:
            env.close()

        mean_loss = round(sum(episode_losses) / len(episode_losses), 4) if episode_losses else None
        mean_grad = (
            round(sum(episode_grad_norms) / len(episode_grad_norms), 4) if episode_grad_norms else None
        )
        critical = 0.0
        final_state = env.state
        if final_state is not None:
            from mrf.logging.coverage import compute_coverage

            cov = compute_coverage(final_state.knowledge, final_state.reachability, scenario)
            critical = float(cov.get("critical", 0))

        curve_row: dict[str, Any] = {
            "episode": episode_index + 1,
            "total_reward": round(episode_reward, 4),
            "steps": episode_steps,
            "epsilon": round(epsilon, 4),
            "loss": mean_loss,
            "grad_norm": mean_grad,
            "buffer_size": len(buffer),
            "critical_coverage": round(critical, 4),
            "success": critical >= 1.0,
        }
        with curve_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(curve_row) + "\n")
        _append_training_curve_csv(config, curve_row)

        if tb_writer is not None:
            tb_writer.add_scalar("train/reward", episode_reward, episode_index + 1)
            tb_writer.add_scalar("train/epsilon", epsilon, episode_index + 1)
            if mean_loss is not None:
                tb_writer.add_scalar("train/loss", mean_loss, episode_index + 1)
            tb_writer.add_scalar("train/critical_coverage", critical, episode_index + 1)

    if tb_writer is not None:
        tb_writer.close()

    hp = dict(config.hyperparameters)
    hp.setdefault("gamma", config.gamma)
    hp.setdefault("epsilon_start", config.epsilon_start)
    hp.setdefault("epsilon_end", config.epsilon_end)
    hp.setdefault("epsilon_decay_episodes", config.epsilon_decay_episodes)

    checkpoint_path = save_dqn_checkpoint(
        config.checkpoint_out,
        agent=agent,
        scenario_id=config.scenario_id,
        hyperparameters=hp,
        training_episodes=config.episodes,
        seed=config.seed,
        training_config_path=config.source_path,
        observation_encoder=config.observation_encoder,
    )

    summary_path = checkpoint_path.parent / f"{checkpoint_path.stem}_training_summary.json"
    summary_payload = {
        "schema_version": "2.0",
        "strategy": "dqn",
        "training_id": config.id,
        "scenario_id": config.scenario_id,
        "observation_encoder": config.observation_encoder,
        "episodes": config.episodes,
        "seed": config.seed,
        "hyperparameters": hp,
        "checkpoint_path": repo_relative_path(checkpoint_path),
        "checkpoint_sha256": file_sha256(checkpoint_path),
        "final_loss": final_loss,
        "buffer_size": len(buffer),
        "training_config_sha256": file_sha256(config.source_path),
        "provenance": collect_provenance(include_packages=True),
    }
    summary_path.write_text(
        json.dumps(summary_payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    return DQNTrainingResult(
        training_id=config.id,
        checkpoint_path=checkpoint_path,
        episodes=config.episodes,
        buffer_size=len(buffer),
        final_loss=final_loss,
    )


def train_dqn_file(path: str | Path, *, log_every: int = 0) -> DQNTrainingResult:
    config = load_training_config(path)
    strategy = config.hyperparameters.get("strategy", "q_learning")
    if strategy == "dqn":
        return train_dqn(config, log_every=log_every)
    from mrf.rl.trainer import train

    tabular = train(config, log_every=log_every)
    return DQNTrainingResult(
        training_id=tabular.training_id,
        checkpoint_path=tabular.checkpoint_path,
        episodes=tabular.episodes,
        buffer_size=0,
        final_loss=None,
    )
