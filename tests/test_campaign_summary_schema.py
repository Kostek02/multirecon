"""Regression tests for frozen campaign summary schema (fixture pins)."""

from __future__ import annotations

import json
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[1]
_FIXTURES = _REPO_ROOT / "tests" / "fixtures" / "campaign_summaries"
_EXPECTED_STRATEGIES = frozenset({"no_recon", "heuristic", "human", "q_learning"})


def _load_summary(name: str) -> dict:
    path = _FIXTURES / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_small_office_matrix_summary_schema():
    summary = _load_summary("small_office_matrix_v1")
    assert summary.get("schema_version")
    assert summary.get("episode_count", 0) > 0
    strategies = set(summary.get("strategies", {}))
    assert _EXPECTED_STRATEGIES <= strategies
    for name in _EXPECTED_STRATEGIES:
        data = summary["strategies"][name]
        assert data["run_count"] >= 1
        assert "coverage" in data
        assert "critical_mean" in data["coverage"]
        assert "stopping" in data
        assert "steps_after_critical_mean" in data["stopping"]


_SMALL_OFFICE_PINNED = {
    "heuristic": {"step_count_mean": 9.0, "critical_mean": 1.0, "steps_after_critical_mean": 2.0},
    "human": {"step_count_mean": 6.0, "critical_mean": 1.0, "steps_after_critical_mean": 1.0},
    "no_recon": {"step_count_mean": 1.0, "critical_mean": 0.0, "steps_after_critical_mean": 0.0},
    "q_learning": {"step_count_mean": 6.0, "critical_mean": 1.0, "steps_after_critical_mean": 1.0},
}

_TINY_OFFICE_PINNED = {
    "heuristic": {"step_count_mean": 5.0, "critical_mean": 1.0},
    "human": {"step_count_mean": 4.0, "critical_mean": 1.0},
    "no_recon": {"step_count_mean": 1.0, "critical_mean": 0.0},
    "q_learning": {"step_count_mean": 4.0, "critical_mean": 1.0},
}


def test_tiny_office_matrix_summary_schema():
    summary = _load_summary("tiny_office_matrix_v1")
    assert summary.get("schema_version")
    assert set(summary.get("strategies", {})) >= _EXPECTED_STRATEGIES


def test_small_office_matrix_v1_pinned_metrics():
    summary = _load_summary("small_office_matrix_v1")
    assert summary["episode_count"] == 4
    for strategy, expected in _SMALL_OFFICE_PINNED.items():
        data = summary["strategies"][strategy]
        assert data["cost"]["step_count_mean"] == expected["step_count_mean"]
        assert data["coverage"]["critical_mean"] == expected["critical_mean"]
        if "steps_after_critical_mean" in expected:
            assert data["stopping"]["steps_after_critical_mean"] == expected["steps_after_critical_mean"]


def test_tiny_office_matrix_v1_pinned_metrics():
    summary = _load_summary("tiny_office_matrix_v1")
    assert summary["episode_count"] == 4
    for strategy, expected in _TINY_OFFICE_PINNED.items():
        data = summary["strategies"][strategy]
        assert data["cost"]["step_count_mean"] == expected["step_count_mean"]
        assert data["coverage"]["critical_mean"] == expected["critical_mean"]
