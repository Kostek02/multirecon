"""Pinned scenario SHA256 registry."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from mrf.config import load_scenario_by_id
from mrf.logging.provenance import file_sha256

_REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = _REPO_ROOT / "experiments" / "scenario_sha_registry.yaml"


def _utc_date() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def scenario_sha256(scenario_id: str) -> str:
    scenario = load_scenario_by_id(scenario_id)
    return file_sha256(scenario.path)


def refresh_registry(scenario_ids: list[str] | None = None) -> dict[str, Any]:
    """Update frozen SHA registry and per-package fixture manifests."""
    ids = scenario_ids or ["tiny_office", "small_office", "budget_pressure_v1"]
    entries: dict[str, Any] = {}
    for sid in ids:
        scenario = load_scenario_by_id(sid)
        sha = file_sha256(scenario.path)
        entries[sid] = {
            "scenario_path": str(scenario.path.relative_to(_REPO_ROOT)),
            "sha256": sha,
            "benchmark_version": scenario.benchmark.version if scenario.benchmark else None,
            "frozen_at": _utc_date(),
        }
        if scenario.fixtures_dir and (scenario.fixtures_dir / "manifest.json").is_file():
            manifest_path = scenario.fixtures_dir / "manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["scenario_sha256"] = sha
            manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    payload = {
        "schema_version": "1.0",
        "description": "Pinned scenario SHA256s for confirmatory runs",
        "updated_at": _utc_date(),
        "scenarios": entries,
    }
    REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY_PATH.write_text(yaml.dump(payload, sort_keys=False, default_flow_style=False), encoding="utf-8")
    return payload


def load_registry() -> dict[str, Any]:
    if not REGISTRY_PATH.is_file():
        return {"scenarios": {}}
    return yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8")) or {"scenarios": {}}
