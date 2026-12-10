"""Campaign artefact registry and contract validation."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from mrf.campaign.config import CampaignConfig
from mrf.campaign.context import CampaignContext
from mrf.logging.provenance import collect_provenance, file_sha256, mrf_version
from mrf.util.retry_io import write_text as retry_write_text

_REPO_ROOT = Path(__file__).resolve().parents[2]

METRIC_NAMES = (
    "critical_coverage",
    "host_coverage",
    "service_coverage",
    "facts_per_action",
    "step_count",
    "steps_after_critical",
    "exploitation_success",
)


@dataclass
class ArtefactSpec:
    path: Path
    required: bool = True
    stage: str = ""


@dataclass
class ContractResult:
    passed: bool
    required_met: int
    required_total: int
    optional_met: int
    optional_total: int
    violations: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


class CampaignArtifacts:
    """Tracks expected and produced campaign artefacts."""

    def __init__(self, ctx: CampaignContext) -> None:
        self.ctx = ctx
        self.specs: list[ArtefactSpec] = []
        self.recorded: set[Path] = set()

    def register_expected(self, config: CampaignConfig, episode_count: int) -> None:
        root = self.ctx.output_root
        strategy_count = len({spec.strategy for spec in config.strategies})
        require_analyse = not self.ctx.skip_analyse and strategy_count >= 2
        self.specs.append(ArtefactSpec(root / "campaign.yaml", required=True, stage="load_config"))
        self.specs.append(ArtefactSpec(root / "README.md", required=False, stage="readme"))
        self.specs.append(ArtefactSpec(root / "INDEX.md", required=False, stage="readme"))
        self.specs.append(ArtefactSpec(root / "campaign_summary.json", required=False, stage="export"))
        trace = self.ctx.campaign_trace_dir
        self.specs.append(
            ArtefactSpec(
                trace / "preflight_report.json",
                required=not self.ctx.skip_validate,
                stage="preflight",
            )
        )
        self.specs.append(ArtefactSpec(trace / "campaign.log", required=True, stage="logging"))

        for exp_id in self.ctx.experiment_ids or [e.id for e in config.to_experiment_configs()]:
            base = self.ctx.experiment_output_dir(exp_id)
            tables = self.ctx.tables_dir(exp_id)
            metrics = self.ctx.metrics_dir(exp_id)
            reports = self.ctx.reports_dir(exp_id)
            figures = self.ctx.figures_dir(exp_id)

            if config.layout == "structured":
                self.specs.extend(
                    [
                        ArtefactSpec(metrics / "summary.json", required=True),
                    ]
                )
                if "csv" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(tables / "tables_descriptive.csv", required=True))
                if "md" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(tables / "tables_descriptive.md", required=True))
                if "tex" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(tables / "tables_descriptive.tex", required=True))
                if require_analyse and "md" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(tables / "tables_inferential.md", required=False))
                if config.outputs.reports:
                    self.specs.extend(
                        [
                            ArtefactSpec(reports / "report.md", required=True),
                            ArtefactSpec(reports / "stopping_report.md", required=True),
                            ArtefactSpec(base / "INDEX.md", required=True),
                        ]
                    )
                for metric in METRIC_NAMES:
                    self.specs.append(
                        ArtefactSpec(metrics / f"analysis_{metric}.json", required=require_analyse)
                    )
                    self.specs.append(
                        ArtefactSpec(figures / f"boxplot_{metric}.png", required=False)
                    )
                self.specs.append(ArtefactSpec(figures / "coverage_curves.png", required=False))
            else:
                self.specs.append(ArtefactSpec(base / "summary.json", required=True))
                if "csv" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(base / "tables_descriptive.csv", required=True))
                if "md" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(base / "tables_descriptive.md", required=True))
                if "tex" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(base / "tables_descriptive.tex", required=True))
                if require_analyse and "md" in config.outputs.export_formats:
                    self.specs.append(ArtefactSpec(base / "tables_inferential.md", required=False))
                if config.outputs.reports:
                    self.specs.extend(
                        [
                            ArtefactSpec(base / "report.md", required=True),
                            ArtefactSpec(base / "stopping_report.md", required=True),
                            ArtefactSpec(base / "INDEX.md", required=True),
                        ]
                    )
                for metric in METRIC_NAMES:
                    self.specs.append(
                        ArtefactSpec(
                            _REPO_ROOT / "logs" / "experiments" / exp_id / f"analysis_{metric}.json",
                            required=require_analyse,
                        )
                    )

    def register_episode_artefacts(self, experiment_id: str) -> None:
        """Register concrete episode paths after execution."""
        if not self.ctx.config.outputs.promote_episodes:
            return
        ep_dir = self.ctx.episodes_dir(experiment_id)
        if not ep_dir.is_dir():
            return
        known = {spec.path.resolve() for spec in self.specs}
        raw_log_names = ("events.jsonl", "manifest.json", "replay.json", "metrics.json")
        for ep in sorted(p for p in ep_dir.iterdir() if p.is_dir()):
            if self.ctx.config.outputs.narratives and not self.ctx.skip_narratives:
                for name in ("narrative.md", "episode_explanation.md"):
                    path = (ep / name).resolve()
                    if path not in known:
                        self.specs.append(
                            ArtefactSpec(ep / name, required=False, stage="narratives")
                        )
                        known.add(path)
            for name in raw_log_names:
                path = (ep / name).resolve()
                if path not in known:
                    self.specs.append(
                        ArtefactSpec(ep / name, required=True, stage="episodes")
                    )
                    known.add(path)
            self.record(ep / "narrative.md")
            self.record(ep / "episode_explanation.md")
            self.record(ep / "events.jsonl")
            self.record(ep / "manifest.json")

    def record(self, path: Path) -> None:
        self.recorded.add(path.resolve())

    def validate(self) -> ContractResult:
        violations: list[str] = []
        warnings: list[str] = []
        required_met = required_total = optional_met = optional_total = 0

        for spec in self.specs:
            exists = spec.path.is_file()
            if spec.required:
                required_total += 1
                if exists:
                    required_met += 1
                else:
                    violations.append(f"missing required: {spec.path}")
            else:
                optional_total += 1
                if exists:
                    optional_met += 1
                else:
                    warnings.append(f"missing optional: {spec.path}")

        passed = len(violations) == 0
        return ContractResult(
            passed=passed,
            required_met=required_met,
            required_total=required_total,
            optional_met=optional_met,
            optional_total=optional_total,
            violations=violations,
            warnings=warnings,
        )

    def write_contract_report(self, result: ContractResult) -> Path:
        path = self.ctx.campaign_trace_dir / "contract_report.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "passed": result.passed,
            "required_met": result.required_met,
            "required_total": result.required_total,
            "optional_met": result.optional_met,
            "optional_total": result.optional_total,
            "violations": result.violations,
            "warnings": result.warnings,
        }
        retry_write_text(path, json.dumps(payload, indent=2) + "\n")
        return path

    def write_campaign_manifest(self, config: CampaignConfig) -> Path:
        root = self.ctx.output_root
        artefacts: list[dict[str, Any]] = []
        for spec in self.specs:
            if spec.path.is_file():
                try:
                    rel = str(spec.path.resolve().relative_to(_REPO_ROOT))
                except ValueError:
                    rel = str(spec.path)
                artefacts.append(
                    {
                        "path": rel,
                        "sha256": file_sha256(spec.path),
                        "required": spec.required,
                    }
                )

        payload = {
            "schema_version": "1.1",
            "campaign_id": config.id,
            "campaign_schema": config.campaign_schema,
            "mrf_version": mrf_version(),
            "config_sha256": file_sha256(config.source_path),
            "provenance": collect_provenance(include_packages=True),
            "experiments": list(self.ctx.experiment_ids),
            "artefacts": artefacts,
            "contract": {
                "required_met": sum(1 for a in artefacts if a.get("required")),
                "required_total": sum(1 for s in self.specs if s.required),
            },
        }
        path = root / "manifest.json"
        retry_write_text(path, json.dumps(payload, indent=2, sort_keys=True) + "\n")
        return path
