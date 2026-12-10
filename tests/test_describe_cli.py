"""Smoke tests for research observability CLIs."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURE_EPISODE = _REPO_ROOT / "tests/fixtures/episodes/heuristic_s42"
CHECKPOINT = _REPO_ROOT / "tests/fixtures/checkpoints/small_office_qlearning.json"


def _run_cli(module: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", module, *args],
        cwd=_REPO_ROOT,
        capture_output=True,
        text=True,
    )


def test_describe_episode_fixture():
    result = _run_cli("mrf.experiment.describe_episode_cli", str(FIXTURE_EPISODE))
    assert result.returncode == 0
    assert "heuristic" in result.stdout
    assert "Step" in result.stdout


def test_describe_strategy_all_iv_groups():
    for name in ("no_recon", "heuristic", "human", "q_learning"):
        args = [name]
        if name == "q_learning":
            args.extend(["--checkpoint", str(CHECKPOINT)])
        result = _run_cli("mrf.report.strategy_cli", *args)
        assert result.returncode == 0, result.stderr
        assert len(result.stdout.strip()) > 20


def test_describe_training_checkpoint():
    result = _run_cli("mrf.rl.describe_training_cli", str(CHECKPOINT))
    assert result.returncode == 0
    assert "Q-table" in result.stdout


def test_describe_results_small_office():
    result = _run_cli("mrf.report.describe_results_cli", "small_office_matrix_001")
    assert result.returncode == 0
    assert "small_office_matrix_001" in result.stdout


def test_episode_diagnostics_trajectory_fixture():
    result = _run_cli(
        "mrf.evaluation.diagnostics_cli",
        "trajectory",
        str(FIXTURE_EPISODE),
    )
    assert result.returncode == 0
    assert "trajectory.csv" in result.stdout


def test_describe_experiment_small_office():
    logs = _REPO_ROOT / "logs/experiments/small_office_matrix_001"
    if not logs.is_dir():
        return
    result = _run_cli("mrf.experiment.describe_experiment_cli", "small_office_matrix_001")
    assert result.returncode == 0
    assert "heuristic" in result.stdout
