"""Tests for batch experiment runner and milestone gates G5/G6."""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from mrf.evaluation.metrics import recompute_experiment_metrics
from mrf.experiment.config import load_experiment_config
from mrf.experiment.runner import run_experiment

MINI_CONFIG = Path(__file__).resolve().parent / "fixtures" / "experiments" / "tiny_office_offline_mini.yaml"
MINI_MATRIX = Path(__file__).resolve().parent / "fixtures" / "experiments" / "tiny_office_matrix_mini.yaml"


def _patch_experiment_paths(monkeypatch, logs_tmp: Path) -> None:
    import mrf.logging.paths as paths

    monkeypatch.setattr(paths, "experiments_root", lambda: logs_tmp)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: logs_tmp / eid)
    monkeypatch.setattr(paths, "experiment_episodes_dir", lambda eid: logs_tmp / eid / "episodes")


def test_run_mini_experiment(logs_tmp: Path, monkeypatch):
    config = replace(load_experiment_config(MINI_CONFIG), id="test_mini_experiment")
    _patch_experiment_paths(monkeypatch, logs_tmp)

    result = run_experiment(config)
    root = logs_tmp / config.id

    assert result.episode_count == 5
    assert (root / "experiment.json").is_file()
    assert (root / "summary.json").is_file()
    assert (root / "summary.csv").is_file()
    assert len(list((root / "episodes").iterdir())) == 5

    for episode_path in (root / "episodes").iterdir():
        assert (episode_path / "metrics.json").is_file()

    summary = json.loads((root / "summary.json").read_text())
    assert set(summary["strategies"]) == {"no_recon", "heuristic", "human"}
    assert summary["strategies"]["heuristic"]["coverage"]["critical_mean"] > summary["strategies"]["no_recon"]["coverage"]["critical_mean"]

    experiment_doc = json.loads((root / "experiment.json").read_text())
    assert experiment_doc["experiment_id"] == config.id
    assert len(experiment_doc["episodes"]) == 5
    assert experiment_doc["episodes"][0]["episode_dir"]


def test_gate_g5_offline_experiment(logs_tmp: Path, monkeypatch):
    _patch_experiment_paths(monkeypatch, logs_tmp)

    config = replace(load_experiment_config(MINI_CONFIG), id="gate_g5")
    result = run_experiment(config)
    root = logs_tmp / config.id

    assert result.episode_count == 5
    summary = json.loads((root / "summary.json").read_text())
    strategies = summary["strategies"]
    assert set(strategies) == {"no_recon", "heuristic", "human"}
    assert strategies["heuristic"]["coverage"]["critical_mean"] > strategies["no_recon"]["coverage"]["critical_mean"]
    assert strategies["human"]["downstream_utility"]["success_rate"] == 1.0

    (root / "summary.json").unlink()
    (root / "summary.csv").unlink()
    for episode_path in (root / "episodes").iterdir():
        (episode_path / "metrics.json").unlink()

    recomputed = recompute_experiment_metrics(config.id)
    assert recomputed["episode_count"] == 5
    assert (root / "summary.json").is_file()
    assert (root / "summary.csv").is_file()


def test_gate_g6_four_strategy_matrix(logs_tmp: Path, monkeypatch):
    _patch_experiment_paths(monkeypatch, logs_tmp)

    config = replace(load_experiment_config(MINI_MATRIX), id="gate_g6")
    result = run_experiment(config)
    root = logs_tmp / config.id

    assert result.episode_count == 7  # 2 + 2 + 1 + 2
    summary = json.loads((root / "summary.json").read_text())
    assert set(summary["strategies"]) == {"no_recon", "heuristic", "human", "q_learning"}
    assert summary["strategies"]["heuristic"]["coverage"]["critical_mean"] > summary["strategies"]["no_recon"]["coverage"]["critical_mean"]
    assert summary["strategies"]["q_learning"]["coverage"]["critical_mean"] > 0

    for episode_path in (root / "episodes").iterdir():
        manifest = json.loads((episode_path / "manifest.json").read_text())
        if manifest["strategy"] == "q_learning":
            assert manifest.get("checkpoint_sha256")
            assert manifest.get("checkpoint_path")

    experiment_doc = json.loads((root / "experiment.json").read_text())
    assert experiment_doc["config_sha256"]
    assert experiment_doc["provenance"]["package_versions"]

    (root / "summary.json").unlink()
    (root / "summary.csv").unlink()
    for episode_path in (root / "episodes").iterdir():
        (episode_path / "metrics.json").unlink()

    recomputed = recompute_experiment_metrics(config.id)
    assert recomputed["episode_count"] == 7
    assert set(recomputed["strategies"]) == {"no_recon", "heuristic", "human", "q_learning"}
