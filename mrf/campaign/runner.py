"""CLI-facing campaign runner."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from mrf.campaign.artifacts import CampaignArtifacts
from mrf.campaign.config import CampaignConfig, load_campaign_config
from mrf.campaign.context import CampaignContext
from mrf.campaign.executor import CAMPAIGN_STAGE_ORDER, CampaignExecutor


@dataclass
class CampaignRunnerOptions:
    output_dir: Path | None = None
    resume: bool = False
    force: bool = False
    dry_run: bool = False
    force_train: bool = False
    skip_train: bool = False
    only_strategy: str | None = None
    seed_override: int | None = None
    repeat_override: int | None = None
    from_stage: str | None = None
    skip_validate: bool = False
    skip_analyse: bool = False
    skip_export: bool = False
    skip_figures: bool = False
    skip_narratives: bool = False
    skip_repro: bool = False
    partial_ok: bool = False
    publish: bool = False
    json_output: bool = False
    verbose: bool = False


@dataclass
class CampaignResult:
    campaign_id: str
    experiment_ids: list[str] = field(default_factory=list)
    results_dir: Path | None = None
    preflight_warnings: list[str] = field(default_factory=list)
    exit_code: int = 0
    dry_run_plan: dict | None = None


class CampaignRunner:
    def __init__(self, executor: CampaignExecutor | None = None) -> None:
        self.executor = executor or CampaignExecutor()

    def run(self, config_path: str | Path, options: CampaignRunnerOptions | None = None) -> CampaignResult:
        opts = options or CampaignRunnerOptions()
        config = load_campaign_config(config_path)

        ctx = CampaignContext.from_config(
            config,
            output_override=opts.output_dir,
            resume=opts.resume,
            force=opts.force,
            skip_validate=opts.skip_validate,
            skip_train=opts.skip_train,
            force_train=opts.force_train,
            skip_narratives=opts.skip_narratives,
            skip_figures=opts.skip_figures,
            skip_repro=opts.skip_repro,
            skip_analyse=opts.skip_analyse,
            skip_export=opts.skip_export,
            partial_ok=opts.partial_ok,
            only_strategy=opts.only_strategy,
            seed_override=opts.seed_override,
            repeat_override=opts.repeat_override,
            from_stage=opts.from_stage,
            progress=not opts.json_output and not opts.dry_run,
        )

        if ctx.progress:
            ctx.emit_progress(f"{config.id} — starting")

        if opts.dry_run:
            plan = self._dry_run_plan(config, ctx)
            return CampaignResult(
                campaign_id=config.id,
                experiment_ids=[e.id for e in config.to_experiment_configs(only_strategy=opts.only_strategy)],
                results_dir=ctx.output_root,
                dry_run_plan=plan,
            )

        artifacts = CampaignArtifacts(ctx)
        exit_code = self.executor.run(ctx, artifacts)

        if ctx.progress and exit_code == 0 and ctx.output_root:
            ctx.emit_progress(f"complete → {ctx.output_root}")

        if exit_code == 0 and ctx.output_root:
            from mrf.report.layout import promote_campaign_to_layout

            detail = promote_campaign_to_layout(ctx.output_root)
            if ctx.progress:
                ctx.emit_progress(f"layout → {detail}")

        if opts.publish and exit_code == 0 and ctx.output_root:
            from mrf.campaign.publish import build_publication_bundle

            bundle = build_publication_bundle(ctx.output_root)
            if ctx.progress:
                ctx.emit_progress(f"publication bundle → {bundle}")

        return CampaignResult(
            campaign_id=config.id,
            experiment_ids=list(ctx.experiment_ids),
            results_dir=ctx.output_root,
            preflight_warnings=list(ctx.warnings),
            exit_code=exit_code,
        )

    def _dry_run_plan(self, config: CampaignConfig, ctx: CampaignContext) -> dict:
        experiments = config.to_experiment_configs(
            only_strategy=ctx.only_strategy,
            seed_override=ctx.seed_override,
            repeat_override=ctx.repeat_override,
        )
        jobs = []
        for exp in experiments:
            for strategy, seed, scripted, _ckpt in exp.iter_episode_jobs():
                jobs.append(
                    {
                        "experiment_id": exp.id,
                        "strategy": strategy,
                        "seed": seed,
                        "scripted": scripted is not None,
                    }
                )
        train = "skipped"
        if config.training and not ctx.skip_train:
            if ctx.force_train or config.training.policy != "never":
                train = config.training.policy
        stages = [s for s in CAMPAIGN_STAGE_ORDER if ctx.should_run_stage(s, CAMPAIGN_STAGE_ORDER)]
        return {
            "campaign_id": config.id,
            "scenario_id": config.scenario_id,
            "backends": list(config.backends),
            "output": str(ctx.output_root),
            "jobs": jobs,
            "stages": stages,
            "training": train,
            "checkpoint": str(config.checkpoint_path()) if config.checkpoint_path() else None,
        }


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
) -> CampaignResult:
    """Backward-compatible shim for mrf.experiment.campaign.run_campaign."""
    opts = CampaignRunnerOptions(
        output_dir=Path(results_dir) if results_dir else None,
        skip_validate=skip_validate,
        skip_analyse=skip_analyse,
        skip_export=skip_export,
        skip_figures=skip_figures,
        skip_narratives=skip_narratives,
        skip_repro=skip_repro,
        **{k: v for k, v in kwargs.items() if k in CampaignRunnerOptions.__dataclass_fields__},
    )
    return CampaignRunner().run(config_path, opts)
