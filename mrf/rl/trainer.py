"""Tabular Q-Learning training — separate from eval-time ``QLearningStrategy``.

Training uses epsilon-greedy online updates; evaluation loads a checkpoint and runs
greedy ``run_episode()`` with full logging. Same ``MultiReconEnv``, different policy.
"""

from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from envs.action import valid_actions
from envs.multirecon_env import MultiReconEnv
from mrf.logging.provenance import collect_provenance, file_sha256, repo_relative_path
from mrf.rl.checkpoint import save_checkpoint
from mrf.rl.config import TrainingConfig, load_training_config
from mrf.rl.encoding import action_key, state_key
from mrf.rl.q_table import QTable


@dataclass
class TrainingResult:
    """Summary of a completed training run."""

    training_id: str
    checkpoint_path: Path
    episodes: int
    state_count: int
    entry_count: int


def _epsilon_for_episode(config: TrainingConfig, episode_index: int) -> float:
    """Linear epsilon decay over epsilon_decay_episodes."""
    if config.epsilon_decay_episodes <= 0:
        return config.epsilon_end
    progress = min(episode_index / config.epsilon_decay_episodes, 1.0)
    return config.epsilon_start + (config.epsilon_end - config.epsilon_start) * progress


def _eval_every(config: TrainingConfig) -> int:
    return int(config.hyperparameters.get("eval_every", 0))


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


def _greedy_holdout_eval(
    q_table: QTable,
    config: TrainingConfig,
    *,
    episode_index: int,
    rng: random.Random,
) -> dict[str, float | int | bool]:
    """Greedy rollout on training scenario (no logging) for holdout metrics."""
    env = MultiReconEnv(
        scenario_id=config.scenario_id,
        log_runs=False,
        strategy="q_learning",
        seed=config.seed + 10_000 + episode_index,
        backend_mode=config.backend_mode,
        observation_encoder=config.observation_encoder,
    )
    steps = 0
    critical = 0.0
    try:
        result = env.reset()
        while not result.terminated and not result.truncated:
            assert env.state is not None
            skey = state_key(result.observation)
            candidates = valid_actions(env.state, env.scenario)
            action = q_table.epsilon_greedy(skey, candidates, 0.0, rng=rng)
            result = env.step(action)
            if result.metadata.get("invalid"):
                continue
            steps += 1
            from mrf.logging.coverage import compute_coverage

            assert env.state is not None
            cov = compute_coverage(env.state.knowledge, env.state.reachability, env.scenario)
            critical = float(cov.get("critical", 0))
    finally:
        env.close()
    return {
        "eval_steps": steps,
        "eval_critical_coverage": round(critical, 4),
        "eval_success": critical >= 1.0,
    }


def train(config: TrainingConfig, *, log_every: int = 0) -> TrainingResult:
    """Train a Q-table offline and write a checkpoint."""
    rng = random.Random(config.seed)
    q_table = QTable(alpha=config.alpha, gamma=config.gamma)

    for episode_index in range(config.episodes):
        epsilon = _epsilon_for_episode(config, episode_index)
        log_runs = log_every > 0 and (episode_index + 1) % log_every == 0
        episode_reward = 0.0
        episode_steps = 0

        env = MultiReconEnv(
            scenario_id=config.scenario_id,
            log_runs=log_runs,
            strategy="q_learning",
            seed=config.seed + episode_index,
            backend_mode=config.backend_mode,
            log_annotations={"training_id": config.id, "training_episode": episode_index + 1},
            observation_encoder=config.observation_encoder,
        )
        try:
            result = env.reset()
            while not result.terminated and not result.truncated:
                assert env.state is not None
                state = env.state
                observation = result.observation
                skey = state_key(observation)
                candidates = valid_actions(state, env.scenario)
                action = q_table.epsilon_greedy(skey, candidates, epsilon, rng=rng)
                akey = action_key(action)

                result = env.step(action)
                if result.metadata.get("invalid"):
                    continue

                next_obs = result.observation
                next_skey = state_key(next_obs)
                assert env.state is not None
                next_valid = valid_actions(env.state, env.scenario)
                q_table.update(skey, akey, result.reward, next_skey, next_valid)
                episode_reward += result.reward
                episode_steps += 1
        finally:
            env.close()

        if episode_index == 0:
            curve_path = config.checkpoint_out.parent / f"{config.checkpoint_out.stem}_training_curve.jsonl"
            curve_path.write_text("", encoding="utf-8")
            csv_path = _training_curve_csv_path(config)
            if csv_path.is_file():
                csv_path.unlink()
        curve_path = config.checkpoint_out.parent / f"{config.checkpoint_out.stem}_training_curve.jsonl"
        curve_row: dict[str, Any] = {
            "episode": episode_index + 1,
            "total_reward": round(episode_reward, 4),
            "steps": episode_steps,
            "epsilon": round(epsilon, 4),
            "state_count": q_table.state_count(),
        }
        eval_every = _eval_every(config)
        if eval_every > 0 and (episode_index + 1) % eval_every == 0:
            curve_row.update(_greedy_holdout_eval(q_table, config, episode_index=episode_index, rng=rng))
        with curve_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(curve_row) + "\n")
        _append_training_curve_csv(config, curve_row)

    checkpoint_path = save_checkpoint(
        config.checkpoint_out,
        q_table=q_table,
        scenario_id=config.scenario_id,
        hyperparameters=config.hyperparameters,
        training_episodes=config.episodes,
        seed=config.seed,
        training_config_path=config.source_path,
        observation_encoder=config.observation_encoder,
    )

    summary_path = checkpoint_path.parent / f"{checkpoint_path.stem}_training_summary.json"
    summary_payload = {
        "schema_version": "1.0",
        "training_id": config.id,
        "scenario_id": config.scenario_id,
        "episodes": config.episodes,
        "seed": config.seed,
        "hyperparameters": config.hyperparameters,
        "checkpoint_path": repo_relative_path(checkpoint_path),
        "checkpoint_sha256": file_sha256(checkpoint_path),
        "state_count": q_table.state_count(),
        "entry_count": q_table.entry_count(),
        "training_config_sha256": file_sha256(config.source_path),
        "observation_encoder": config.observation_encoder,
        "provenance": collect_provenance(include_packages=True),
    }
    summary_path.write_text(
        json.dumps(summary_payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    return TrainingResult(
        training_id=config.id,
        checkpoint_path=checkpoint_path,
        episodes=config.episodes,
        state_count=q_table.state_count(),
        entry_count=q_table.entry_count(),
    )


def train_file(path: str | Path, *, log_every: int = 0) -> TrainingResult:
    """Load training YAML and run training."""
    return train(load_training_config(path), log_every=log_every)
