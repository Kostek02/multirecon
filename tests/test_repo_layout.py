"""Repository hygiene after framework reset."""

from __future__ import annotations

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

_ALLOWED_EXPERIMENT_ROOT_YAMLS = {
    "scenario_sha_registry.yaml",
    "scenario_catalogue_v1.yaml",
}


def _git_tracked_under_results() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "results"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return []
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def test_results_dir_policy():
    results = REPO_ROOT / "results"
    assert (results / "README.md").is_file()
    tracked = _git_tracked_under_results()
    # ICT ship: claim pack + freeze details; forbid staging trees results/exp*
    allowed_prefixes = ("results/report/", "results/details/")
    allowed_exact = {"results/README.md", "results/.gitkeep"}
    extras = [
        path
        for path in tracked
        if path not in allowed_exact and not path.startswith(allowed_prefixes)
    ]
    assert not extras, f"unexpected committed results files: {sorted(extras)[:20]}"


def test_experiment_layout():
    assert (REPO_ROOT / "experiments" / "protocols" / "confirmatory_v1_0_1.yaml").is_file()
    assert (REPO_ROOT / "experiments" / "protocols" / "confirmatory_v2_0_0.yaml").is_file()
    assert (REPO_ROOT / "docs" / "architecture.md").is_file()
    assert (REPO_ROOT / "docs" / "strategies.md").is_file()
    assert (REPO_ROOT / "experiments" / "campaigns" / "smoke" / "tiny_office_smoke.yaml").is_file()
    assert (REPO_ROOT / "experiments" / "dissertation" / "manifest.json").is_file()
    assert (REPO_ROOT / "experiments" / "training" / "tiny_office_qlearning.yaml").is_file()
    legacy_root = [
        p
        for p in (REPO_ROOT / "experiments").glob("*.yaml")
        if p.name not in _ALLOWED_EXPERIMENT_ROOT_YAMLS
    ]
    assert legacy_root == [], f"root experiment YAMLs should be migrated: {legacy_root}"


def test_no_finder_duplicate_paths():
    skip_parts = {".git", ".venv", "logs", "results", "__pycache__", "node_modules", ".pytest_cache"}
    for path in REPO_ROOT.rglob("*"):
        if skip_parts.intersection(path.parts):
            continue
        if " 2" in path.name or " 3" in path.name:
            raise AssertionError(f"Finder duplicate path: {path}")
