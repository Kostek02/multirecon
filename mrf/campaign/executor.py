"""Stage DAG execution."""

from __future__ import annotations

import shutil
import time
from typing import TYPE_CHECKING

from mrf.campaign.artifacts import CampaignArtifacts
from mrf.campaign.context import CampaignContext
from mrf.campaign.stages.pipeline import (
    ContractStage,
    ExperimentPipelineStage,
    LoadConfigStage,
    PreflightStage,
    ReadmeStage,
    TrainRLStage,
)

if TYPE_CHECKING:
    from mrf.campaign.stages.base import StageResult

CAMPAIGN_STAGE_ORDER = [
    "load_config",
    "preflight",
    "train_rl",
    "experiment_pipeline",
    "validate_contract",
    "write_readme",
]


class CampaignExecutor:
    def __init__(self) -> None:
        self.load_config = LoadConfigStage()
        self.preflight = PreflightStage()
        self.train_rl = TrainRLStage()
        self.experiment_pipeline = ExperimentPipelineStage()
        self.contract = ContractStage()
        self.readme = ReadmeStage()

    def run(self, ctx: CampaignContext, artifacts: CampaignArtifacts) -> int:
        if ctx.config.execution.parallel:
            ctx.warnings.append("execution.parallel not implemented")
            ctx.emit_progress("note: parallel execution not yet implemented")

        if ctx.force and ctx.output_root.is_dir():
            shutil.rmtree(ctx.output_root)

        if ctx.force:
            from mrf.logging.paths import experiment_dir

            for exp_cfg in ctx.config.to_experiment_configs(
                only_strategy=ctx.only_strategy,
                seed_override=ctx.seed_override,
                repeat_override=ctx.repeat_override,
            ):
                exp_logs = experiment_dir(exp_cfg.id)
                if exp_logs.is_dir():
                    shutil.rmtree(exp_logs)

        ctx.stage_status.setdefault("_meta", {})["started_at"] = ctx.stage_status.get("_meta", {}).get(
            "started_at"
        ) or _now()
        ctx.artifacts = artifacts
        ctx.save_state("running")

        stages: list[tuple[str, object]] = [
            ("load_config", self.load_config),
            ("preflight", self.preflight),
            ("train_rl", self.train_rl),
            ("experiment_pipeline", self.experiment_pipeline),
        ]

        for name, stage in stages:
            if not ctx.should_run_stage(name, CAMPAIGN_STAGE_ORDER):
                ctx.log_event(name, "skipped", reason="resume")
                continue
            ctx.emit_progress(f"stage: {name}…")
            t0 = time.monotonic()
            result: StageResult = stage.run(ctx)  # type: ignore[union-attr]
            ctx.log_event(name, result.status, result.message, duration_ms=int((time.monotonic() - t0) * 1000))
            if result.status == "failed":
                ctx.save_state("failed")
                ctx.emit_progress(f"stage {name} FAILED")
                return 1
            if result.status != "skipped":
                ctx.emit_progress(f"stage {name} complete")
            ctx.warnings.extend(result.warnings)

        if ctx.should_run_stage("validate_contract", CAMPAIGN_STAGE_ORDER):
            t0 = time.monotonic()
            contract_result = self.contract.run(ctx, artifacts)
            ctx.log_event(
                "validate_contract",
                contract_result.status,
                contract_result.message,
                duration_ms=int((time.monotonic() - t0) * 1000),
            )
            if contract_result.status == "failed":
                ctx.save_state("partial")
                ctx.emit_progress("contract validation FAILED")
                return 3
            ctx.emit_progress("contract validation OK")

        if ctx.should_run_stage("write_readme", CAMPAIGN_STAGE_ORDER):
            self.readme.run(ctx)

        _write_global_campaign_manifest(ctx)
        return 0


def _now() -> str:
    from datetime import datetime, timezone

    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _write_global_campaign_manifest(ctx: CampaignContext) -> None:
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]
    manifest_path = root / "results" / ".last_campaign.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(
        json.dumps(
            {
                "config": str(ctx.config.source_path.resolve()),
                "campaign_id": ctx.campaign_id,
                "experiment_ids": ctx.experiment_ids,
                "results_dir": str(ctx.output_root),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
