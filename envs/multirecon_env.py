"""Strategy-facing environment API (D013).

``MultiReconEnv`` wraps ``envs.episode.step`` with optional ``EpisodeLogger`` and
``ScanBackend``. Strategies call ``reset()`` / ``step()`` / ``close()`` — not Gymnasium.
"""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path

from typing import Any

from envs import episode
from envs.action import Action, ActionType
from envs.observation import DEFAULT_OBSERVATION_ENCODER, knowledge_to_observation
from envs.reward import RewardBreakdown
from envs.state import EnvState
from envs.types import EpisodeResult, StepResult
from mrf.config import Scenario, load_scenario_by_id
from mrf.executor.nmap import create_scan_backend
from mrf.scenario.seed_overrides import apply_seed_overrides, seed_override_metadata
from mrf.executor.scan_backend import ScanBackend, ScanResult
from mrf.logging.episode_logger import EpisodeLogger


class MultiReconEnv:
    """Single entry point for strategy–environment interaction.

    Responsibilities:
    - Hold ``EnvState`` and delegate each action to ``envs.episode.step``
    - Invoke ``ScanBackend`` for scan actions (fixture, live, or replay)
    - Optionally record steps via ``EpisodeLogger`` (research artefacts)

    Inputs: scenario id or ``Scenario``, backend mode, logging flags.
    Outputs: ``StepResult`` per step; ``EpisodeResult`` metadata on completion.
    """

    def __init__(
        self,
        scenario_id: str = "tiny_office",
        *,
        scenario: Scenario | None = None,
        scan_backend: ScanBackend | None = None,
        logs_root: Path | str = "logs/episodes",
        log_runs: bool = True,
        strategy: str | None = None,
        seed: int | None = None,
        experiment_id: str | None = None,
        backend_mode: str = "offline_fixture",
        run_context: str | None = None,
        log_annotations: dict | None = None,
        observation_encoder: str = DEFAULT_OBSERVATION_ENCODER,
    ) -> None:
        base_scenario = scenario or load_scenario_by_id(scenario_id)
        self.scenario = apply_seed_overrides(base_scenario, seed)
        effective_backend = backend_mode
        obs_model = getattr(self.scenario, "observation_model", None)
        if (
            backend_mode == "offline_fixture"
            and obs_model is not None
            and obs_model.enabled
        ):
            effective_backend = "stochastic_fixture"
        self.scan_backend = scan_backend or create_scan_backend(effective_backend, seed=seed)
        self.logs_root = Path(logs_root)
        self.log_runs = log_runs
        self.strategy = strategy
        self.seed = seed
        self.experiment_id = experiment_id
        self.backend_mode = effective_backend if scan_backend is None else backend_mode
        from mrf.logging.paths import RUN_CONTEXT_EPISODE

        self.run_context = run_context or RUN_CONTEXT_EPISODE
        self.log_annotations = dict(log_annotations or {})
        self.observation_encoder = observation_encoder
        override_meta = seed_override_metadata(base_scenario, seed)
        if override_meta:
            self.log_annotations.setdefault("seed_overrides", {}).update(override_meta)

        self._state: EnvState | None = None
        self._logger: EpisodeLogger | None = None
        self._episode_finished = False
        self._closed = False
        self._last_termination_reason = "stop"
        self._step_annotations: dict[str, Any] = {}

    @property
    def step_annotations(self) -> dict[str, Any]:
        """Per-step metadata from the strategy runner (e.g. heuristic_rule)."""
        return self._step_annotations

    @property
    def state(self) -> EnvState | None:
        return self._state

    def reset(self) -> StepResult:
        """Start a new episode. Returns initial observation as StepResult."""
        if self._closed:
            raise RuntimeError("environment is closed")

        self._state = EnvState.initial(self.scenario)
        self._episode_finished = False
        self._last_termination_reason = "stop"
        reachability = self._state.reachability
        assert reachability is not None

        if self.log_runs:
            if self._logger is not None:
                self._logger.close()
            self._logger = EpisodeLogger(
                self.logs_root,
                self.scenario,
                strategy=self.strategy,
                seed=self.seed,
                experiment_id=self.experiment_id,
                backend_mode=self.backend_mode,
                run_context=self.run_context,
                annotations=self.log_annotations,
            )
            self._logger.start_episode(self._state)

        observation = knowledge_to_observation(
            self._state.knowledge,
            self.scenario,
            reachability,
            encoder_id=self.observation_encoder,
            env_state=self._state,
        )
        return StepResult(
            action=None,
            observation=observation,
            reward=0.0,
            reward_breakdown=RewardBreakdown(0.0, 0.0, 0.0, 0.0, 0.0),
            terminated=False,
            truncated=False,
            metadata={
                "phase": "reset",
                "budget_remaining": self._state.budget_remaining,
            },
        )

    def step(self, action: Action) -> StepResult:
        """Execute one reconnaissance action."""
        if self._closed:
            raise RuntimeError("environment is closed")
        if self._state is None:
            raise RuntimeError("call reset() before step()")
        if self._episode_finished:
            raise RuntimeError("episode already finished")

        before_state = deepcopy(self._state)
        result = episode.step(
            action,
            state=self._state,
            scenario=self.scenario,
            scan_backend=self.scan_backend,
            observation_encoder=self.observation_encoder,
        )

        scan_result = result.metadata.get("_scan_result")
        if not isinstance(scan_result, ScanResult):
            scan_result = None

        if action.type is ActionType.STOP and result.terminated:
            self._last_termination_reason = "stop"
        elif result.terminated and action.type is not ActionType.STOP:
            self._last_termination_reason = "budget_exhausted"

        if self._logger is not None:
            if self.log_annotations.get("rca_observations") and result.observation is not None:
                self._step_annotations["observation_vector"] = list(result.observation)
            self._logger.log_step(
                before_state,
                result,
                self._state,
                scan_result=scan_result,
                step_annotations=dict(self._step_annotations),
            )
            self._step_annotations.clear()

        if result.terminated or result.truncated:
            self._episode_finished = True
            if self._logger is not None:
                self._logger.finish_episode(
                    self._state,
                    terminated=result.terminated,
                    truncated=result.truncated,
                    termination_reason=self._last_termination_reason,
                )

        return result

    def close(self) -> None:
        """Release logger resources."""
        if self._logger is not None:
            self._logger.close()
            self._logger = None
        self._closed = True

    def run_until_stop(self, actions: list[Action]) -> EpisodeResult:
        """Drive a fixed action sequence until STOP, budget exhaustion, or sequence end."""
        self.reset()
        last = None
        for action in actions:
            last = self.step(action)
            if last.terminated or last.truncated:
                break
        else:
            last = self.step(Action(type=ActionType.STOP))

        assert self._state is not None
        assert last is not None
        episode_result = EpisodeResult(
            scenario_id=self.scenario.id,
            total_reward=self._state.total_reward,
            step_count=self._state.steps,
            terminated=last.terminated,
            truncated=last.truncated,
            run_id=self._logger.episode_id if self._logger else "",
            metadata={
                "run_dir": str(self._logger.episode_dir) if self._logger else "",
                "episode_id": self._logger.episode_id if self._logger else "",
            },
        )
        return episode_result
