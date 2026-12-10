"""Load benchmark packages from ``scenarios/{id}/scenario.yaml``.

``load_scenario()`` defaults to ``tiny_office`` when path is None.
``resolve_scenario_path`` tries package layout first, then legacy flat YAML paths.
"""

from __future__ import annotations

from pathlib import Path

import yaml

from mrf.scenario.schema import (
    Scenario,
    ScenarioValidationError,
    repo_root_from_scenario_path,
    validate_scenario_document,
)

_REPO_ROOT = Path(__file__).resolve().parents[2]
_SCENARIOS_DIR = _REPO_ROOT / "scenarios"


def resolve_scenario_path(scenario_id: str, *, repo_root: Path | None = None) -> Path:
    """Resolve a scenario id to its YAML path."""
    root = repo_root or _REPO_ROOT
    scenarios_dir = root / "scenarios"
    slug = scenario_id.replace("-", "_")
    candidates = [
        scenarios_dir / "v2" / slug / "scenario.yaml",
        scenarios_dir / slug / "scenario.yaml",
        scenarios_dir / f"{slug}.yaml",
        scenarios_dir / f"{scenario_id}.yaml",
    ]
    for path in candidates:
        if path.is_file():
            return path.resolve()
    raise FileNotFoundError(f"no scenario YAML found for id '{scenario_id}' under {scenarios_dir}")


def load_scenario(path: str | Path | None = None) -> Scenario:
    """Load and validate a scenario. Defaults to ``tiny_office`` when *path* is None."""
    if path is None:
        scenario_path = resolve_scenario_path("tiny_office")
    else:
        scenario_path = Path(path)
    if not scenario_path.is_file():
        raise FileNotFoundError(f"scenario file not found: {scenario_path}")

    raw = yaml.safe_load(scenario_path.read_text(encoding="utf-8"))
    if raw is None:
        raise ScenarioValidationError(f"scenario file is empty: {scenario_path}")

    repo_root = repo_root_from_scenario_path(scenario_path)
    return validate_scenario_document(raw, scenario_path=scenario_path, repo_root=repo_root)


def load_scenario_by_id(scenario_id: str, *, repo_root: Path | None = None) -> Scenario:
    """Load a scenario by its id (e.g. tiny_office)."""
    root = repo_root or _REPO_ROOT
    path = resolve_scenario_path(scenario_id, repo_root=root)
    return load_scenario(path)
