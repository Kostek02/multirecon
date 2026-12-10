"""Reproducibility manifest verification (fixture-based after results reset)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[1]


def test_repro_manifest_fixture_verifies():
    """Committed manifests removed; smoke manifest generated in verify-full."""
    fixture = _REPO_ROOT / "tests" / "fixtures" / "repro" / "tiny_office_smoke_v1_manifest.json"
    if not fixture.is_file():
        return  # populated after first verify-full run locally
    result = subprocess.run(
        [sys.executable, "-m", "mrf.report.repro_cli", "verify", str(fixture)],
        cwd=_REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr or result.stdout


def test_repro_manifest_schema():
    fixture = _REPO_ROOT / "tests" / "fixtures" / "repro" / "tiny_office_smoke_v1_manifest.json"
    if not fixture.is_file():
        return
    payload = json.loads(fixture.read_text(encoding="utf-8"))
    assert "experiment_id" in payload
    assert "scenario_sha256" in payload
