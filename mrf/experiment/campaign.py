"""Thin wrapper; real campaign logic lives in mrf.campaign."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from mrf.campaign.config import CampaignConfig, OutputSpec
from mrf.campaign.context import CampaignContext
from mrf.campaign.preflight import PreflightSuite
from mrf.campaign.runner import run_campaign as _run_campaign
from mrf.experiment.config import ExperimentConfig


@dataclass
class CampaignResult:
    experiment_ids: list[str] = field(default_factory=list)
    results_dirs: list[Path] = field(default_factory=list)
    preflight_warnings: list[str] = field(default_factory=list)


def _wrap_experiment_config(config: ExperimentConfig) -> CampaignConfig:
    return CampaignConfig(
        id=config.id,
        scenario_id=config.scenario_id,
        backends=config.backends or (config.backend_mode,),
        strategies=config.runs,
        source_path=config.source_path,
        phase=config.campaign_phase,
        protocol_path=config.protocol_path,
        repeat=config.repeat,
        layout="legacy",
        outputs=OutputSpec(),
    )


def preflight_campaign(config: ExperimentConfig, *, require_live: bool = False) -> list[str]:
    """Validate scenario and optional live deployment before running.

    .. deprecated::
        Use ``mrf.campaign.preflight.PreflightSuite`` via ``mrf-run campaign``.
    """
    wrapped = _wrap_experiment_config(config)
    if require_live and "live" not in wrapped.backends:
        wrapped = CampaignConfig(
            id=wrapped.id,
            scenario_id=wrapped.scenario_id,
            backends=wrapped.backends + ("live",),
            strategies=wrapped.strategies,
            source_path=wrapped.source_path,
            phase=wrapped.phase,
            protocol_path=wrapped.protocol_path,
            repeat=wrapped.repeat,
            layout=wrapped.layout,
            outputs=wrapped.outputs,
        )
    ctx = CampaignContext.from_config(wrapped)
    report = PreflightSuite().run(ctx)
    issues: list[str] = []
    for err in report.errors:
        issues.append(f"{err.check}:{err.message}")
    for warn in report.warnings:
        issues.append(f"{warn.check}_warn:{warn.message}")
    return issues


def run_campaign(
    config_path: str | Path,
    *,
    skip_validate: bool = False,
    skip_analyse: bool = False,
    skip_export: bool = False,
    skip_figures: bool = False,
    skip_narratives: bool = False,
    skip_repro: bool = False,
    results_dir: Path | str | None = None,
    **kwargs,
):
    """Run full research pipeline (shim → CampaignRunner)."""
    result = _run_campaign(
        config_path,
        skip_validate=skip_validate,
        skip_analyse=skip_analyse,
        skip_export=skip_export,
        skip_figures=skip_figures,
        skip_narratives=skip_narratives,
        skip_repro=skip_repro,
        results_dir=results_dir,
        **kwargs,
    )
    dirs = [result.results_dir] if result.results_dir else []
    return CampaignResult(
        experiment_ids=result.experiment_ids,
        results_dirs=[d for d in dirs if d is not None],
        preflight_warnings=result.preflight_warnings,
    )
