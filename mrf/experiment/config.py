"""Experiment YAML configuration loading and validation."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from envs.action import Action, ActionType
from envs.encoders import DEFAULT_OBSERVATION_ENCODER, SUPPORTED_OBSERVATION_ENCODERS

_REPO_ROOT = Path(__file__).resolve().parents[2]


class ExperimentConfigError(ValueError):
    """Raised when experiment YAML is invalid."""


@dataclass(frozen=True)
class ScriptedHumanRun:
    """One scripted human episode for unattended batch runs."""

    seed: int
    actions: tuple[Action, ...]


@dataclass(frozen=True)
class StrategyRunSpec:
    """Runs for one strategy within an experiment."""

    strategy: str
    seeds: tuple[int, ...] = ()
    scripted: tuple[ScriptedHumanRun, ...] = ()
    checkpoint: Path | None = None


@dataclass(frozen=True)
class ExperimentConfig:
    """Validated offline experiment definition."""

    id: str
    scenario_id: str
    backend_mode: str
    runs: tuple[StrategyRunSpec, ...]
    source_path: Path = field(repr=False, compare=False)
    campaign_phase: str = "exploratory"
    protocol_path: Path | None = None
    backends: tuple[str, ...] = ()
    repeat: int = 1
    log_annotations: dict[str, Any] = field(default_factory=dict)
    min_n_for_inferential: int = 5
    observation_encoder: str = DEFAULT_OBSERVATION_ENCODER

    def iter_episode_jobs(
        self,
    ) -> list[tuple[str, int | None, tuple[Action, ...] | None, Path | None]]:
        """Expand config into (strategy, seed, scripted_actions, checkpoint) jobs."""
        jobs: list[tuple[str, int | None, tuple[Action, ...] | None, Path | None]] = []
        for spec in self.runs:
            if spec.scripted:
                for entry in spec.scripted:
                    jobs.append((spec.strategy, entry.seed, entry.actions, spec.checkpoint))
            else:
                for seed in spec.seeds:
                    jobs.append((spec.strategy, seed, None, spec.checkpoint))
        return jobs


def _parse_action(raw: dict[str, Any]) -> Action:
    if not isinstance(raw, dict):
        raise ExperimentConfigError("action must be a mapping")
    action_type = raw.get("type")
    if action_type is None:
        raise ExperimentConfigError("action requires type")
    try:
        atype = ActionType(action_type)
    except ValueError as exc:
        raise ExperimentConfigError(f"unknown action type: {action_type}") from exc
    return Action(
        type=atype,
        target_subnet=raw.get("target_subnet"),
        target_host=raw.get("target_host"),
    )


def _resolve_checkpoint_path(raw: str | None) -> Path | None:
    if not raw:
        return None
    path = Path(raw)
    if not path.is_absolute():
        path = (_REPO_ROOT / path).resolve()
    return path


def _parse_strategy_run(
    raw: dict[str, Any],
    *,
    config_path: Path,
    repeat: int = 1,
) -> StrategyRunSpec:
    strategy = raw.get("strategy")
    if not strategy or not isinstance(strategy, str):
        raise ExperimentConfigError("each run requires strategy")

    seeds_raw = raw.get("seeds", [])
    scripted_raw = raw.get("scripted", [])
    checkpoint = _resolve_checkpoint_path(raw.get("checkpoint"))

    if seeds_raw and scripted_raw:
        raise ExperimentConfigError(f"run for {strategy!r} cannot have both seeds and scripted")

    if not seeds_raw and not scripted_raw:
        raise ExperimentConfigError(f"run for {strategy!r} requires seeds or scripted")

    if strategy in ("q_learning", "dqn") and checkpoint is None:
        raise ExperimentConfigError(f"{strategy} runs require checkpoint")

    if strategy not in ("q_learning", "dqn") and checkpoint is not None:
        raise ExperimentConfigError(f"checkpoint is only valid for q_learning/dqn, not {strategy!r}")

    seeds = tuple(int(s) for s in seeds_raw)
    if scripted_raw and repeat > 1:
        raise ExperimentConfigError("repeat applies to seeds-based runs only, not scripted human")

    if seeds and repeat > 1:
        seeds = tuple(range(1, repeat + 1))
    scripted: list[ScriptedHumanRun] = []
    for entry in scripted_raw:
        if not isinstance(entry, dict):
            raise ExperimentConfigError("scripted entry must be a mapping")
        if "seed" not in entry:
            raise ExperimentConfigError("scripted entry requires seed")
        actions_raw = entry.get("actions", [])
        if not actions_raw:
            raise ExperimentConfigError("scripted entry requires actions")
        actions = tuple(_parse_action(a) for a in actions_raw)
        scripted.append(ScriptedHumanRun(seed=int(entry["seed"]), actions=actions))

    return StrategyRunSpec(
        strategy=strategy,
        seeds=seeds,
        scripted=tuple(scripted),
        checkpoint=checkpoint,
    )


def load_experiment_config(path: str | Path) -> ExperimentConfig:
    """Load and validate an experiment YAML file."""
    config_path = Path(path).resolve()
    if not config_path.is_file():
        raise FileNotFoundError(f"experiment config not found: {config_path}")

    raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ExperimentConfigError("experiment file must be a mapping")

    block = raw.get("experiment")
    if not isinstance(block, dict):
        raise ExperimentConfigError("experiment file requires top-level 'experiment' key")

    experiment_id = block.get("id")
    if not experiment_id or not isinstance(experiment_id, str):
        raise ExperimentConfigError("experiment.id is required")

    scenario_id = block.get("scenario_id", "tiny_office")
    if not isinstance(scenario_id, str):
        raise ExperimentConfigError("experiment.scenario_id must be a string")

    backend_mode = block.get("backend_mode", "offline_fixture")
    backends_raw = block.get("backends")
    backends: tuple[str, ...] = ()
    if backends_raw is not None:
        if not isinstance(backends_raw, list) or not backends_raw:
            raise ExperimentConfigError("experiment.backends must be a non-empty list")
        backends = tuple(str(b) for b in backends_raw)
        for b in backends:
            if b not in {"offline_fixture", "live"}:
                raise ExperimentConfigError(f"unsupported backend in backends: {b!r}")
        backend_mode = backends[0]
    elif backend_mode not in {"offline_fixture", "live"}:
        raise ExperimentConfigError(f"unsupported backend_mode: {backend_mode!r}")

    repeat = int(block.get("repeat", 1))
    if repeat < 1:
        raise ExperimentConfigError("experiment.repeat must be >= 1")

    runs_raw = block.get("runs")
    if not isinstance(runs_raw, list) or not runs_raw:
        raise ExperimentConfigError("experiment.runs must be a non-empty list")

    runs = tuple(_parse_strategy_run(r, config_path=config_path, repeat=repeat) for r in runs_raw)

    campaign_phase = block.get("campaign_phase", "exploratory")
    if campaign_phase not in {"exploratory", "confirmatory", "pilot"}:
        raise ExperimentConfigError(f"unsupported campaign_phase: {campaign_phase!r}")

    protocol_raw = block.get("protocol")
    protocol_path = None
    if protocol_raw:
        protocol_path = Path(protocol_raw)
        if not protocol_path.is_absolute():
            protocol_path = (_REPO_ROOT / protocol_path).resolve()

    observation_encoder = block.get("observation_encoder", DEFAULT_OBSERVATION_ENCODER)
    if observation_encoder not in SUPPORTED_OBSERVATION_ENCODERS:
        raise ExperimentConfigError(
            f"unsupported observation_encoder: {observation_encoder!r}; "
            f"supported: {sorted(SUPPORTED_OBSERVATION_ENCODERS)}"
        )

    return ExperimentConfig(
        id=experiment_id,
        scenario_id=scenario_id,
        backend_mode=backend_mode,
        runs=runs,
        source_path=config_path,
        campaign_phase=campaign_phase,
        protocol_path=protocol_path,
        backends=backends,
        repeat=repeat,
        observation_encoder=str(observation_encoder),
    )
