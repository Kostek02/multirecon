"""Tests for inferential statistics."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mrf.analysis.stats import analyse_experiment, load_episode_metric_values

pytest.importorskip("scipy")


def _write_metrics(episode_dir: Path, strategy: str, critical: float) -> None:
    episode_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "strategy": strategy,
        "coverage": {"critical": critical, "host": critical, "service": critical, "topology": critical},
        "efficiency": {"facts_per_action": critical},
        "cost": {"step_count": 1},
        "downstream_utility": {"success": critical >= 0.5},
    }
    (episode_dir / "metrics.json").write_text(json.dumps(payload), encoding="utf-8")


def test_load_episode_metric_values(logs_tmp: Path, monkeypatch):
    import mrf.analysis.stats as analysis_stats

    exp_id = "stats_fixture"
    root = logs_tmp / exp_id
    monkeypatch.setattr(analysis_stats, "experiment_dir", lambda eid: logs_tmp / eid)

    _write_metrics(root / "episodes" / "ep_a", "no_recon", 0.0)
    _write_metrics(root / "episodes" / "ep_b", "heuristic", 1.0)

    grouped = load_episode_metric_values(exp_id, metric="critical_coverage")
    assert grouped["no_recon"] == [0.0]
    assert grouped["heuristic"] == [1.0]


def test_analyse_experiment_detects_difference(logs_tmp: Path, monkeypatch):
    import mrf.analysis.stats as analysis_stats

    exp_id = "stats_kw"
    root = logs_tmp / exp_id
    monkeypatch.setattr(analysis_stats, "experiment_dir", lambda eid: logs_tmp / eid)

    for i, value in enumerate([0.0, 0.0, 0.0, 0.0, 0.0]):
        _write_metrics(root / "episodes" / f"no_{i}", "no_recon", value)
    for i, value in enumerate([1.0, 1.0, 1.0, 1.0, 1.0]):
        _write_metrics(root / "episodes" / f"heur_{i}", "heuristic", value)

    result = analyse_experiment(exp_id, metric="critical_coverage", write=True)
    assert result["kruskal_wallis"]["significant"] is True
    assert len(result["pairwise_mann_whitney"]) == 1
    assert result["pairwise_mann_whitney"][0]["significant"] is True
    assert "vargha_delaney_a12" in result["pairwise_mann_whitney"][0]
    assert result["pairwise_mann_whitney"][0]["vargha_delaney_a12"] == 1.0
    assert (root / "analysis_critical_coverage.json").is_file()


def test_analyse_reports_limitations_for_identical_runs(logs_tmp: Path, monkeypatch):
    import mrf.analysis.stats as analysis_stats

    exp_id = "stats_limits"
    root = logs_tmp / exp_id
    monkeypatch.setattr(analysis_stats, "experiment_dir", lambda eid: logs_tmp / eid)

    for i in range(5):
        _write_metrics(root / "episodes" / f"no_{i}", "no_recon", 0.0)
        _write_metrics(root / "episodes" / f"heur_{i}", "heuristic", 1.0)
    _write_metrics(root / "episodes" / "human_0", "human", 1.0)

    result = analyse_experiment(exp_id, metric="critical_coverage", write=False)
    limitations = result["limitations"]
    assert "identical_distribution:no_recon" in limitations["flags"]
    assert "human_oracle_underpowered" in limitations["flags"]
    assert limitations["guidance"]


def test_analyse_all_identical_groups_no_crash(logs_tmp: Path, monkeypatch):
    import mrf.analysis.stats as analysis_stats

    exp_id = "stats_degenerate"
    root = logs_tmp / exp_id
    monkeypatch.setattr(analysis_stats, "experiment_dir", lambda eid: logs_tmp / eid)

    for i in range(5):
        _write_metrics(root / "episodes" / f"no_{i}", "no_recon", 0.0)
        _write_metrics(root / "episodes" / f"heur_{i}", "heuristic", 0.0)
        _write_metrics(root / "episodes" / f"ql_{i}", "q_learning", 0.0)

    result = analyse_experiment(exp_id, metric="critical_coverage", write=False)
    assert result["kruskal_wallis"]["degenerate"] is True
    assert result["kruskal_wallis"]["p_value"] == 1.0
    assert result["kruskal_wallis"]["significant"] is False


def test_analyse_insufficient_strategies_raises(logs_tmp: Path, monkeypatch):
    import mrf.analysis.stats as analysis_stats

    exp_id = "stats_one"
    root = logs_tmp / exp_id
    monkeypatch.setattr(analysis_stats, "experiment_dir", lambda eid: logs_tmp / eid)
    _write_metrics(root / "episodes" / "ep_a", "heuristic", 1.0)

    result = analyse_experiment(exp_id, write=False)
    assert result["skipped"] is True
    assert "fewer than two" in result["reason"]
