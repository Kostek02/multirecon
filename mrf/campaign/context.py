"""Mutable campaign runtime state."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mrf.campaign.config import CampaignConfig, LayoutMode
from mrf.logging.provenance import collect_provenance, file_sha256

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


@dataclass
class CampaignContext:
    """Runtime state for one campaign execution."""

    config: CampaignConfig
    output_root: Path
    warnings: list[str] = field(default_factory=list)
    experiment_ids: list[str] = field(default_factory=list)
    stage_status: dict[str, dict[str, Any]] = field(default_factory=dict)
    job_status: dict[str, str] = field(default_factory=dict)

    resume: bool = False
    force: bool = False
    skip_validate: bool = False
    skip_train: bool = False
    force_train: bool = False
    skip_narratives: bool = False
    skip_figures: bool = False
    skip_repro: bool = False
    skip_analyse: bool = False
    skip_export: bool = False
    partial_ok: bool = False
    only_strategy: str | None = None
    seed_override: int | None = None
    repeat_override: int | None = None
    from_stage: str | None = None
    progress: bool = True
    artifacts: Any = None

    @classmethod
    def from_config(
        cls,
        config: CampaignConfig,
        *,
        output_override: Path | None = None,
        **options: Any,
    ) -> CampaignContext:
        root = config.output_root(output_override)
        ctx = cls(config=config, output_root=root)
        for key, value in options.items():
            if hasattr(ctx, key):
                setattr(ctx, key, value)
        return ctx

    @property
    def campaign_id(self) -> str:
        return self.config.id

    @property
    def layout(self) -> LayoutMode:
        return self.config.layout

    @property
    def state_path(self) -> Path:
        return self.output_root / ".campaign_state.json"

    @property
    def logs_dir(self) -> Path:
        """Campaign orchestrator trace (preflight, contract). Prefer ``campaign_trace_dir``."""
        return self.output_root / "campaign_trace"

    @property
    def campaign_trace_dir(self) -> Path:
        return self.output_root / "campaign_trace"

    @property
    def campaign_log_path(self) -> Path:
        return self.logs_dir / "campaign.log"

    def experiment_output_dir(self, experiment_id: str) -> Path:
        if self.config.multi_backend:
            return self.output_root / "experiments" / experiment_id
        if experiment_id != self.campaign_id and experiment_id.startswith(f"{self.campaign_id}__"):
            return self.output_root / "slices" / experiment_id
        return self.output_root

    def tables_dir(self, experiment_id: str) -> Path:
        base = self.experiment_output_dir(experiment_id)
        return base / "tables" if self.layout == "structured" else base

    def figures_dir(self, experiment_id: str) -> Path:
        base = self.experiment_output_dir(experiment_id)
        return base / "figures" if self.layout == "structured" else base / "figures"

    def reports_dir(self, experiment_id: str) -> Path:
        base = self.experiment_output_dir(experiment_id)
        return base / "reports" if self.layout == "structured" else base

    def metrics_dir(self, experiment_id: str) -> Path:
        base = self.experiment_output_dir(experiment_id)
        return base / "metrics" if self.layout == "structured" else base

    def episodes_dir(self, experiment_id: str) -> Path:
        base = self.experiment_output_dir(experiment_id)
        return base / "episodes"

    def repro_dir(self) -> Path:
        return self.output_root / "repro"

    def config_sha256(self) -> str:
        return file_sha256(self.config.source_path)

    def load_state(self) -> dict[str, Any] | None:
        if not self.state_path.is_file():
            return None
        return json.loads(self.state_path.read_text(encoding="utf-8"))

    def save_state(self, status: str = "running") -> None:
        self.output_root.mkdir(parents=True, exist_ok=True)
        payload = {
            "schema_version": "1.0",
            "campaign_id": self.campaign_id,
            "config_sha256": self.config_sha256(),
            "started_at": self.stage_status.get("_meta", {}).get("started_at", _utc_now_iso()),
            "updated_at": _utc_now_iso(),
            "status": status,
            "stages": {k: v for k, v in self.stage_status.items() if not k.startswith("_")},
            "jobs": self.job_status,
            "experiments": list(self.experiment_ids),
        }
        self.state_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    def mark_stage(self, name: str, status: str, **extra: Any) -> None:
        entry = {"status": status, "updated_at": _utc_now_iso(), **extra}
        self.stage_status[name] = entry
        self.save_state()

    def stage_complete(self, name: str) -> bool:
        if self.force:
            return False
        if not self.resume:
            return False
        state = self.load_state()
        if state is None:
            return False
        if state.get("config_sha256") != self.config_sha256():
            return False
        stage = state.get("stages", {}).get(name, {})
        return stage.get("status") == "complete"

    def should_run_stage(self, name: str, stage_order: list[str]) -> bool:
        if self.from_stage and name in stage_order:
            return stage_order.index(name) >= stage_order.index(self.from_stage)
        if self.stage_complete(name):
            return False
        return True

    def log_event(self, stage: str, status: str, message: str = "", **fields: Any) -> None:
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        record = {
            "ts": _utc_now_iso(),
            "stage": stage,
            "status": status,
            "message": message,
            **fields,
        }
        with self.campaign_log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, sort_keys=True) + "\n")

    def emit_progress(self, message: str) -> None:
        """Print researcher-facing progress when enabled."""
        if self.progress:
            print(f"[campaign] {message}", flush=True)

    def copy_frozen_config(self) -> Path:
        dest = self.output_root / "campaign.yaml"
        self.output_root.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(self.config.source_path.read_bytes())
        return dest

    def provenance(self) -> dict[str, Any]:
        return collect_provenance(include_packages=True)
