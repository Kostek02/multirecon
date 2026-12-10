"""Campaign YAML configuration loading and validation."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

import yaml

from envs.encoders import DEFAULT_OBSERVATION_ENCODER, SUPPORTED_OBSERVATION_ENCODERS
from mrf.experiment.config import (
    ExperimentConfig,
    ExperimentConfigError,
    StrategyRunSpec,
    _parse_strategy_run,
)

_REPO_ROOT = Path(__file__).resolve().parents[2]

LayoutMode = Literal["legacy", "structured"]
TrainingPolicy = Literal["never", "if_missing", "always"]


class CampaignConfigError(ValueError):
    """Raised when campaign YAML is invalid."""


@dataclass(frozen=True)
class BenchmarkSpec:
    validate: bool = True
    tier: str | None = None
    require_oracle_path: bool = False


@dataclass(frozen=True)
class OutputSpec:
    root: Path = field(default_factory=lambda: _REPO_ROOT / "results")
    narratives: bool = True
    figures: bool = True
    reports: bool = True
    export_formats: tuple[str, ...] = ("csv", "md", "tex")
    promote_episodes: bool = True


@dataclass(frozen=True)
class AnalysisSpec:
    explainability: str = "minimal"
    min_n_for_inferential: int = 5


@dataclass(frozen=True)
class ParitySpec:
    check: bool = False


@dataclass(frozen=True)
class LiveAcceptanceSpec:
    enabled: bool = False
    critical_coverage_delta_max: float = 0.05
    step_count_delta_max: float = 2.0


@dataclass(frozen=True)
class ExecutionSpec:
    parallel: bool = False
    max_workers: int = 1
    episode_retry: int = 0


@dataclass(frozen=True)
class LiveSpec:
    auto_deploy: bool = False
    teardown: bool = False


@dataclass(frozen=True)
class TrainingSpec:
    config_path: Path | None = None
    policy: TrainingPolicy = "if_missing"
    checkpoint_out: Path | None = None


@dataclass(frozen=True)
class CampaignConfig:
    """Validated campaign definition."""

    id: str
    scenario_id: str
    backends: tuple[str, ...]
    strategies: tuple[StrategyRunSpec, ...]
    source_path: Path
    phase: str = "exploratory"
    protocol_path: Path | None = None
    repeat: int = 1
    benchmark: BenchmarkSpec = field(default_factory=BenchmarkSpec)
    outputs: OutputSpec = field(default_factory=OutputSpec)
    analysis: AnalysisSpec = field(default_factory=AnalysisSpec)
    parity: ParitySpec = field(default_factory=ParitySpec)
    live_acceptance: LiveAcceptanceSpec = field(default_factory=LiveAcceptanceSpec)
    execution: ExecutionSpec = field(default_factory=ExecutionSpec)
    live: LiveSpec = field(default_factory=LiveSpec)
    training: TrainingSpec | None = None
    layout: LayoutMode = "structured"
    campaign_schema: str = "1.0"
    observation_encoder: str = DEFAULT_OBSERVATION_ENCODER
    holdout_scenarios: tuple[str, ...] = ()

    def scenario_slices(self) -> tuple[tuple[str, str], ...]:
        """Train scenario plus optional holdout evaluation slices (scenario_id, id_suffix)."""
        slices: list[tuple[str, str]] = [(self.scenario_id, "")]
        for holdout in self.holdout_scenarios:
            slices.append((holdout, f"__{holdout}"))
        return tuple(slices)

    @property
    def multi_backend(self) -> bool:
        return len(self.backends) > 1

    def checkpoint_path(self) -> Path | None:
        for spec in self.strategies:
            if spec.checkpoint is not None:
                return spec.checkpoint
        if self.training and self.training.checkpoint_out:
            return self.training.checkpoint_out
        return None

    def to_experiment_configs(
        self,
        *,
        only_strategy: str | None = None,
        seed_override: int | None = None,
        repeat_override: int | None = None,
    ) -> list[ExperimentConfig]:
        """Materialize one ExperimentConfig per backend sweep slice."""
        repeat = repeat_override if repeat_override is not None else self.repeat
        runs = self.strategies
        if only_strategy is not None:
            runs = tuple(s for s in runs if s.strategy == only_strategy)
            if not runs:
                raise CampaignConfigError(f"strategy not in campaign: {only_strategy!r}")

        if seed_override is not None:
            adjusted: list[StrategyRunSpec] = []
            for spec in runs:
                if spec.scripted:
                    adjusted.append(spec)
                else:
                    adjusted.append(
                        StrategyRunSpec(
                            strategy=spec.strategy,
                            seeds=(seed_override,),
                            scripted=spec.scripted,
                            checkpoint=spec.checkpoint,
                        )
                    )
            runs = tuple(adjusted)

        configs: list[ExperimentConfig] = []
        train_scenario = self.scenario_id
        for scenario_id, scenario_suffix in self.scenario_slices():
            is_train = scenario_id == train_scenario
            if is_train:
                slice_runs = runs
            else:
                # Holdout: scripted human paths are train-scenario-specific; DQN checkpoints
                # are tied to training topology observation size.
                slice_runs = tuple(
                    s
                    for s in runs
                    if not s.scripted and s.strategy in ("heuristic", "q_learning", "dqn")
                )
            for backend in self.backends:
                backend_suffix = "" if len(self.backends) <= 1 else f"_{backend}"
                exp_id = f"{self.id}{scenario_suffix}{backend_suffix}"
                annotations: dict[str, Any] = {"explainability": self.analysis.explainability}
                if not is_train:
                    annotations["evaluation_slice"] = "holdout"
                    annotations["train_scenario_id"] = train_scenario
                else:
                    annotations["evaluation_slice"] = "train"
                configs.append(
                    ExperimentConfig(
                        id=exp_id,
                        scenario_id=scenario_id,
                        backend_mode=backend,
                        runs=slice_runs,
                        source_path=self.source_path,
                        campaign_phase=self.phase,
                        protocol_path=self.protocol_path,
                        backends=(),
                        repeat=repeat,
                        log_annotations=annotations,
                        min_n_for_inferential=self.analysis.min_n_for_inferential,
                        observation_encoder=self.observation_encoder,
                    )
                )
        return configs

    def output_root(self, output_override: Path | None = None) -> Path:
        base = output_override if output_override else self.outputs.root
        return base / self.id


def _resolve_path(raw: str | Path) -> Path:
    path = Path(raw)
    if not path.is_absolute():
        path = (_REPO_ROOT / path).resolve()
    return path


def _parse_training(block: dict[str, Any] | None) -> TrainingSpec | None:
    if not block:
        return None
    policy = block.get("policy", "if_missing")
    if policy not in {"never", "if_missing", "always"}:
        raise CampaignConfigError(f"unsupported training.policy: {policy!r}")
    config_raw = block.get("config")
    if not config_raw:
        # Confirmatory freeze: training.policy: never with no train YAML is valid.
        if policy == "never":
            checkpoint_out = None
            if block.get("checkpoint_out"):
                checkpoint_out = _resolve_path(block["checkpoint_out"])
            return TrainingSpec(config_path=None, policy=policy, checkpoint_out=checkpoint_out)
        raise CampaignConfigError("campaign.training requires config")
    config_path = _resolve_path(config_raw)
    checkpoint_out = None
    if block.get("checkpoint_out"):
        checkpoint_out = _resolve_path(block["checkpoint_out"])
    return TrainingSpec(config_path=config_path, policy=policy, checkpoint_out=checkpoint_out)


def _parse_campaign_block(block: dict[str, Any], config_path: Path) -> CampaignConfig:
    campaign_id = block.get("id")
    if not campaign_id or not isinstance(campaign_id, str):
        raise CampaignConfigError("campaign.id is required")

    scenario_id = block.get("scenario_id", "tiny_office")
    if not isinstance(scenario_id, str):
        raise CampaignConfigError("campaign.scenario_id must be a string")

    phase = block.get("phase", "exploratory")
    if phase not in {"exploratory", "confirmatory", "pilot"}:
        raise CampaignConfigError(f"unsupported campaign.phase: {phase!r}")

    backends_raw = block.get("backends", ["offline_fixture"])
    if not isinstance(backends_raw, list) or not backends_raw:
        raise CampaignConfigError("campaign.backends must be a non-empty list")
    backends = tuple(str(b) for b in backends_raw)
    for b in backends:
        if b not in {"offline_fixture", "live"}:
            raise CampaignConfigError(f"unsupported backend: {b!r}")

    repeat = int(block.get("repeat", 1))
    if repeat < 1:
        raise CampaignConfigError("campaign.repeat must be >= 1")

    strategies_raw = block.get("strategies")
    if not isinstance(strategies_raw, list) or not strategies_raw:
        raise CampaignConfigError("campaign.strategies must be a non-empty list")

    observation_encoder = block.get("observation_encoder", DEFAULT_OBSERVATION_ENCODER)
    if observation_encoder not in SUPPORTED_OBSERVATION_ENCODERS:
        raise CampaignConfigError(
            f"unsupported observation_encoder: {observation_encoder!r}; "
            f"supported: {sorted(SUPPORTED_OBSERVATION_ENCODERS)}"
        )

    # Fairness rule: per-strategy encoder must match campaign encoder (or be omitted).
    for raw_strategy in strategies_raw:
        if not isinstance(raw_strategy, dict):
            continue
        strat_enc = raw_strategy.get("observation_encoder")
        if strat_enc is not None and strat_enc != observation_encoder:
            raise CampaignConfigError(
                f"strategy {raw_strategy.get('strategy')!r} observation_encoder "
                f"{strat_enc!r} disagrees with campaign encoder {observation_encoder!r}"
            )

    strategies = tuple(
        _parse_strategy_run(s, config_path=config_path, repeat=repeat) for s in strategies_raw
    )

    protocol_path = None
    if block.get("protocol"):
        protocol_path = _resolve_path(block["protocol"])

    benchmark_raw = block.get("benchmark", {}) or {}
    benchmark = BenchmarkSpec(
        validate=bool(benchmark_raw.get("validate", True)),
        tier=benchmark_raw.get("tier"),
        require_oracle_path=bool(benchmark_raw.get("require_oracle_path", False)),
    )

    outputs_raw = block.get("outputs", {}) or {}
    root_raw = outputs_raw.get("root", "results")
    outputs = OutputSpec(
        root=_resolve_path(root_raw) if Path(root_raw).is_absolute() else (_REPO_ROOT / root_raw).resolve(),
        narratives=bool(outputs_raw.get("narratives", True)),
        figures=bool(outputs_raw.get("figures", True)),
        reports=bool(outputs_raw.get("reports", True)),
        export_formats=tuple(outputs_raw.get("export_formats", ["csv", "md", "tex"])),
        promote_episodes=bool(outputs_raw.get("promote_episodes", True)),
    )

    analysis_raw = block.get("analysis", {}) or {}
    analysis = AnalysisSpec(
        explainability=str(analysis_raw.get("explainability", "minimal")),
        min_n_for_inferential=int(analysis_raw.get("min_n_for_inferential", 5)),
    )

    parity_raw = block.get("parity", {}) or {}
    parity = ParitySpec(check=bool(parity_raw.get("check", False)))

    live_acceptance_raw = block.get("live_acceptance", {}) or {}
    live_acceptance = LiveAcceptanceSpec(
        enabled=bool(live_acceptance_raw.get("enabled", False)),
        critical_coverage_delta_max=float(live_acceptance_raw.get("critical_coverage_delta_max", 0.05)),
        step_count_delta_max=float(live_acceptance_raw.get("step_count_delta_max", 2.0)),
    )

    execution_raw = block.get("execution", {}) or {}
    execution = ExecutionSpec(
        parallel=bool(execution_raw.get("parallel", False)),
        max_workers=int(execution_raw.get("max_workers", 1)),
        episode_retry=int(execution_raw.get("episode_retry", 0)),
    )

    live_raw = block.get("live", {}) or {}
    live = LiveSpec(
        auto_deploy=bool(live_raw.get("auto_deploy", False)),
        teardown=bool(live_raw.get("teardown", False)),
    )

    training = _parse_training(block.get("training"))
    if phase == "confirmatory" and training is not None and training.policy != "never":
        raise CampaignConfigError(
            f"confirmatory training.policy must be 'never', got {training.policy!r}"
        )

    holdout_raw = block.get("holdout_scenarios", []) or []
    if not isinstance(holdout_raw, list):
        raise CampaignConfigError("campaign.holdout_scenarios must be a list")
    holdout_scenarios = tuple(str(h) for h in holdout_raw)

    return CampaignConfig(
        id=campaign_id,
        scenario_id=scenario_id,
        backends=backends,
        strategies=strategies,
        source_path=config_path,
        phase=phase,
        protocol_path=protocol_path,
        repeat=repeat,
        benchmark=benchmark,
        outputs=outputs,
        analysis=analysis,
        parity=parity,
        live_acceptance=live_acceptance,
        execution=execution,
        live=live,
        training=training,
        layout="structured",
        campaign_schema="1.0",
        observation_encoder=str(observation_encoder),
        holdout_scenarios=holdout_scenarios,
    )


def load_campaign_config(path: str | Path) -> CampaignConfig:
    """Load campaign or legacy experiment YAML."""
    from mrf.campaign.compat import experiment_to_campaign

    config_path = Path(path).resolve()
    if not config_path.is_file():
        raise FileNotFoundError(f"campaign config not found: {config_path}")

    raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise CampaignConfigError("config file must be a mapping")

    schema = raw.get("campaign_schema", "1.0")
    if "campaign" in raw:
        if not isinstance(raw["campaign"], dict):
            raise CampaignConfigError("campaign key must be a mapping")
        cfg = _parse_campaign_block(raw["campaign"], config_path)
        return cfg

    if "experiment" in raw:
        return experiment_to_campaign(raw, config_path)

    raise CampaignConfigError("config requires top-level 'campaign' or 'experiment' key")
