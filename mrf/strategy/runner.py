"""Drive one full episode: strategy → MultiReconEnv → optional EpisodeLogger.

All four IV strategies use this path. Experiment batching calls it per seed/strategy.
"""

from __future__ import annotations

from pathlib import Path

from envs.action import valid_actions
from envs.observation import DEFAULT_OBSERVATION_ENCODER
from envs.multirecon_env import MultiReconEnv
from envs.types import EpisodeResult
from mrf.executor.scan_backend import ScanBackend
from mrf.logging.decision_trace import build_decision_trace
from strategy.agent_context import AgentContext
from strategy.base import Strategy


def run_episode(
    strategy: Strategy,
    *,
    scenario_id: str = "tiny_office",
    scan_backend: ScanBackend | None = None,
    logs_root: Path | str = "logs/episodes",
    log_runs: bool = True,
    seed: int | None = None,
    experiment_id: str | None = None,
    backend_mode: str = "offline_fixture",
    run_context: str | None = None,
    log_annotations: dict | None = None,
    write_narrative: bool = True,
    observation_encoder: str | None = None,
) -> EpisodeResult:
    """Run one episode; return summary metadata including ``episode_dir`` when logged."""
    annotations = dict(log_annotations or {})
    explainability = annotations.get("explainability", "minimal")
    if explainability == "full" and "rca_observations" not in annotations:
        annotations["rca_observations"] = True
    if strategy.name in ("q_learning", "dqn") and "rca_observations" not in annotations:
        annotations["rca_observations"] = True
    human_mode = annotations.get("human_mode", "batch")

    env = MultiReconEnv(
        scenario_id=scenario_id,
        scan_backend=scan_backend,
        logs_root=logs_root,
        log_runs=log_runs,
        strategy=strategy.name,
        seed=seed,
        experiment_id=experiment_id,
        backend_mode=backend_mode,
        run_context=run_context,
        log_annotations=annotations,
        observation_encoder=observation_encoder or DEFAULT_OBSERVATION_ENCODER,
    )
    try:
        result = env.reset()
        while not result.terminated and not result.truncated:
            assert env.state is not None
            legal = valid_actions(env.state, env.scenario)
            agent_ctx = AgentContext(
                step_result=result,
                state=env.state,
                legal_actions=tuple(legal),
                observation_encoder=observation_encoder or DEFAULT_OBSERVATION_ENCODER,
            )
            action = strategy.select_action(result, env.state, env.scenario)
            env.step_annotations["agent_context_v2"] = {
                "uses_v2": agent_ctx.uses_v2,
                "legal_count": len(legal),
                "mission_probability": (
                    agent_ctx.belief.mission_probability if agent_ctx.belief else None
                ),
            }
            rule = getattr(strategy, "last_heuristic_rule", None)
            if rule:
                env.step_annotations["heuristic_rule"] = rule
            rule_trace = getattr(strategy, "last_rule_evaluation_trace", None)
            if rule_trace:
                env.step_annotations["rule_evaluation_trace"] = rule_trace
            ctx_fn = getattr(strategy, "selection_context", None)
            if ctx_fn is not None:
                rl_ctx = ctx_fn(result, env.state, env.scenario)
                if rl_ctx:
                    key = "dqn_context" if strategy.name == "dqn" else "q_learning_context"
                    env.step_annotations[key] = rl_ctx
            oracle_idx = getattr(strategy, "_oracle_step_index", None)
            if strategy.name == "human" and human_mode == "interactive":
                reasoning = getattr(strategy, "last_human_reasoning", None)
                if reasoning:
                    env.step_annotations["human_reasoning"] = reasoning
                menu_idx = getattr(strategy, "last_menu_choice_index", None)
                if menu_idx is not None:
                    env.step_annotations["menu_choice_index"] = menu_idx
                snapshot = getattr(strategy, "last_valid_actions_snapshot", None)
                if snapshot:
                    env.step_annotations["valid_actions_snapshot"] = snapshot
            env.step_annotations["decision_trace"] = build_decision_trace(
                strategy,
                state=env.state,
                scenario=env.scenario,
                legal_actions=legal,
                step_annotations=env.step_annotations,
                observation=list(result.observation) if result.observation else None,
                human_mode=human_mode,
                oracle_step_index=oracle_idx,
            )
            result = env.step(action)

        assert env.state is not None
        episode_dir = ""
        episode_id = ""
        if env._logger is not None:
            episode_dir = str(env._logger.episode_dir)
            episode_id = env._logger.episode_id
            if write_narrative and log_runs:
                from mrf.experiment.explanation import write_episode_explanation
                from mrf.experiment.narrative import write_episode_narrative

                write_episode_narrative(episode_dir)
                write_episode_explanation(episode_dir)

        return EpisodeResult(
            scenario_id=env.scenario.id,
            total_reward=env.state.total_reward,
            step_count=env.state.steps,
            terminated=result.terminated,
            truncated=result.truncated,
            run_id=episode_id,
            metadata={
                "episode_dir": episode_dir,
                "episode_id": episode_id,
            },
        )
    finally:
        env.close()
