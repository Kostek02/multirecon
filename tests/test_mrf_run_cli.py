"""Tests for mrf-run CLI."""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from mrf.experiment.cli import main
from mrf.experiment.config import load_experiment_config
from mrf.experiment.runner import run_experiment
from mrf.evaluation.metrics import recompute_experiment_metrics


def test_cli_episode(logs_tmp: Path):
    code = main(
        [
            "episode",
            "--strategy",
            "no_recon",
            "--seed",
            "7",
            "--logs-root",
            str(logs_tmp),
        ]
    )
    assert code == 0
    assert any(logs_tmp.iterdir())


def test_cli_experiment_and_metrics(logs_tmp: Path, monkeypatch):
    import mrf.logging.paths as paths

    experiments_root = logs_tmp.parent / "experiments_cli"
    experiments_root.mkdir(exist_ok=True)
    monkeypatch.setattr(paths, "experiments_root", lambda: experiments_root)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: experiments_root / eid)
    monkeypatch.setattr(
        paths, "experiment_episodes_dir", lambda eid: experiments_root / eid / "episodes"
    )

    mini = Path(__file__).resolve().parent / "fixtures" / "experiments" / "tiny_office_offline_mini.yaml"
    config = replace(load_experiment_config(mini), id="cli_mini_test")

    run_experiment(config)

    code = main(["metrics", "--experiment", config.id])
    assert code == 0
    summary = json.loads((experiments_root / config.id / "summary.json").read_text())
    assert summary["episode_count"] == 5

    recomputed = recompute_experiment_metrics(config.id)
    assert recomputed["episode_count"] == 5
