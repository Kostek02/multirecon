"""Documentation consistency for the pruned submission tree."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

_REPO_ROOT = Path(__file__).resolve().parents[1]
_README = _REPO_ROOT / "README.md"
_KEPT_DOCS = ("docs/CONFIGURATION.md", "docs/architecture.md", "docs/strategies.md")


def _scenario_validation_status(scenario_id: str) -> str:
    path = _REPO_ROOT / "scenarios" / scenario_id / "scenario.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data["scenario"]["benchmark"]["validation_status"]


def test_kept_docs_exist():
    for rel in _KEPT_DOCS:
        path = _REPO_ROOT / rel
        assert path.is_file(), f"missing kept doc: {rel}"
        assert path.stat().st_size > 0


def test_readme_links_smoke_yaml():
    text = _README.read_text(encoding="utf-8")
    assert "experiments/dissertation/" in text
    assert "docs/architecture.md" in text or "mrf/" in text


def test_scenario_yaml_validation_status():
    for scenario_id, expected in (
        ("tiny_office", "validated_live"),
        ("small_office", "validated_live"),
        ("budget_pressure_v1", "validated_offline"),
    ):
        assert _scenario_validation_status(scenario_id) == expected


def test_training_summary_checkpoint_paths_are_relative():
    for name in (
        "tiny_office_qlearning_training_summary.json",
        "small_office_qlearning_training_summary.json",
    ):
        payload = json.loads(
            (_REPO_ROOT / "tests/fixtures/checkpoints" / name).read_text(encoding="utf-8")
        )
        path = payload["checkpoint_path"]
        assert not Path(path).is_absolute(), f"{name} must use repo-relative checkpoint_path"
        assert path.startswith("tests/fixtures/checkpoints/")
