"""Tests for artefact export and reporting."""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

import pytest

from mrf.evaluation.export import export_experiment
from mrf.experiment.config import load_experiment_config
from mrf.experiment.runner import run_experiment
from mrf.report.scenario import generate_scenario_report, write_scenario_report

MINI_MATRIX = Path(__file__).resolve().parent / "fixtures" / "experiments" / "tiny_office_matrix_mini.yaml"


def test_write_scenario_report(tmp_path: Path):
    out = write_scenario_report("tiny_office", tmp_path / "tiny_office.md")
    text = out.read_text(encoding="utf-8")
    assert "# Tiny Office" in text
    assert "db01" in text
    assert "mermaid" in text


def test_generate_scenario_report_contains_observation_size():
    from mrf.config import load_scenario_by_id

    text = generate_scenario_report(load_scenario_by_id("tiny_office"))
    assert "Observation dimensions" in text
    assert "Initial branching factor" in text
    assert "Connectivity matrix" in text
    assert "Docker containers" in text
    assert "Physical deployment" in text


def test_export_experiment_from_gate_g6(logs_tmp: Path, monkeypatch):
    import mrf.analysis.stats as analysis_stats
    import mrf.evaluation.export as export_mod
    import mrf.logging.paths as paths

    monkeypatch.setattr(paths, "experiments_root", lambda: logs_tmp)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: logs_tmp / eid)
    monkeypatch.setattr(paths, "experiment_episodes_dir", lambda eid: logs_tmp / eid / "episodes")
    monkeypatch.setattr(analysis_stats, "experiment_dir", lambda eid: logs_tmp / eid)
    monkeypatch.setattr(export_mod, "experiment_dir", lambda eid: logs_tmp / eid)

    config = replace(load_experiment_config(MINI_MATRIX), id="export_fixture")
    run_experiment(config)
    analysis_stats.analyse_all_metrics(config.id)

    out = logs_tmp / "results"
    paths_written = export_experiment(config.id, output_dir=out)
    assert paths_written["descriptive_csv"].is_file()
    assert paths_written["descriptive_tex"].is_file()
    assert paths_written["descriptive_md"].is_file()
    assert paths_written["inferential_md"].is_file()

    from mrf.report.experiment import write_experiment_report

    report_path = write_experiment_report(config.id, output_path=out / config.id / "report.md")
    assert report_path.is_file()
    text = report_path.read_text(encoding="utf-8")
    assert f"Experiment report: `{config.id}`" in text
    assert "## Descriptive statistics" in text


def test_plot_strategy_boxplots_smoke(logs_tmp: Path, monkeypatch):
    pytest.importorskip("matplotlib")
    import mrf.analysis.stats as analysis_stats
    import mrf.evaluation.plots as plots_mod
    import mrf.logging.paths as paths

    monkeypatch.setattr(paths, "experiments_root", lambda: logs_tmp)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: logs_tmp / eid)
    monkeypatch.setattr(paths, "experiment_episodes_dir", lambda eid: logs_tmp / eid / "episodes")
    monkeypatch.setattr(analysis_stats, "experiment_dir", lambda eid: logs_tmp / eid)
    monkeypatch.setattr(plots_mod, "experiment_dir", lambda eid: logs_tmp / eid)

    config = replace(load_experiment_config(MINI_MATRIX), id="plot_fixture")
    run_experiment(config)
    written = plots_mod.plot_strategy_boxplots(config.id, metrics=("critical_coverage",), output_dir=logs_tmp / "figs")
    assert written and written[0].is_file()


def test_build_nmap_command():
    from envs.action import Action, ActionType
    from mrf.executor.nmap import build_nmap_command

    cmd = build_nmap_command(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"), "10.10.1.11-13")
    assert "-sV" in cmd
    assert "10.10.1.11-13" in cmd


def test_create_scan_backend_modes():
    from mrf.executor.nmap import create_scan_backend
    from mrf.executor.scan_backend import OfflineFixtureBackend
    from mrf.executor.nmap import LiveNmapBackend

    assert isinstance(create_scan_backend("offline_fixture"), OfflineFixtureBackend)
    assert isinstance(create_scan_backend("live"), LiveNmapBackend)


@pytest.mark.parametrize(
    "name",
    [
        "multirecon",
        "mrf-reset",
        "mrf-run",
        "mrf-train",
        "mrf-analyse",
        "mrf-benchmark",
        "mrf-export",
        "mrf-describe-scenario",
        "mrf-describe-strategy",
        "mrf-report",
        "mrf-figures",
        "mrf-repro",
    ],
)
def test_console_script_entry_points_resolve(name: str):
    from importlib.metadata import entry_points

    eps = {ep.name: ep for ep in entry_points(group="console_scripts")}
    assert name in eps
    main = eps[name].load()
    assert callable(main)
