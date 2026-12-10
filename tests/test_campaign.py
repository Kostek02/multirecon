"""Tests for campaign orchestrator."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mrf.campaign.config import CampaignConfigError, load_campaign_config
from mrf.campaign.runner import CampaignRunner, CampaignRunnerOptions
from mrf.experiment.config import load_experiment_config


def test_load_legacy_experiment_yaml():
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_offline_mini.yaml"
    cfg = load_campaign_config(path)
    assert cfg.id == "tiny_office_offline_mini"
    assert cfg.layout == "legacy"
    assert len(cfg.strategies) >= 1


def test_load_migrated_campaign_yaml():
    cfg = load_campaign_config("experiments/campaigns/smoke/tiny_office_smoke.yaml")
    assert cfg.id == "tiny_office_smoke"
    assert cfg.layout == "structured"
    assert len(cfg.strategies) == 4
    assert cfg.benchmark.tier == "validation"


def test_load_campaign_schema_yaml():
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"
    cfg = load_campaign_config(path)
    assert cfg.id == "tiny_office_campaign_test"
    assert cfg.layout == "structured"
    assert len(cfg.strategies) == 2


def test_campaign_dry_run():
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"
    result = CampaignRunner().run(
        path,
        CampaignRunnerOptions(dry_run=True, skip_validate=True),
    )
    assert result.dry_run_plan is not None
    assert result.dry_run_plan["campaign_id"] == "tiny_office_campaign_test"
    assert len(result.dry_run_plan["jobs"]) == 2


def test_campaign_config_to_experiments():
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"
    cfg = load_campaign_config(path)
    exps = cfg.to_experiment_configs(only_strategy="heuristic", seed_override=3)
    assert len(exps) == 1
    jobs = exps[0].iter_episode_jobs()
    assert len(jobs) == 1
    assert jobs[0][0] == "heuristic"
    assert jobs[0][1] == 3


def test_legacy_compat_matches_experiment_loader():
    legacy_path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_offline_mini.yaml"
    exp = load_experiment_config(legacy_path)
    camp = load_campaign_config(legacy_path)
    assert camp.id == exp.id
    assert camp.scenario_id == exp.scenario_id


@pytest.mark.slow
def test_campaign_run_mini(tmp_path, monkeypatch):
    import mrf.logging.paths as paths

    logs_root = tmp_path / "logs" / "experiments"
    logs_root.mkdir(parents=True)
    monkeypatch.setattr(paths, "experiments_root", lambda: logs_root)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: logs_root / eid)
    monkeypatch.setattr(paths, "experiment_episodes_dir", lambda eid: logs_root / eid / "episodes")

    results_root = tmp_path / "results"
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"

    result = CampaignRunner().run(
        path,
        CampaignRunnerOptions(
            output_dir=results_root,
            skip_validate=True,
            skip_figures=True,
            skip_narratives=True,
            skip_repro=True,
            partial_ok=True,
        ),
    )
    assert result.exit_code == 0
    out = results_root / "tiny_office_campaign_test"
    assert out.is_dir()
    assert (out / "campaign.yaml").is_file()
    assert (out / "README.md").is_file()
    assert (out / "INDEX.md").is_file()
    state = json.loads((out / ".campaign_state.json").read_text())
    assert state["status"] == "completed"


def test_campaign_resume_skips_completed(tmp_path, monkeypatch):
    import mrf.logging.paths as paths

    logs_root = tmp_path / "logs" / "experiments"
    logs_root.mkdir(parents=True)
    monkeypatch.setattr(paths, "experiments_root", lambda: logs_root)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: logs_root / eid)
    monkeypatch.setattr(paths, "experiment_episodes_dir", lambda eid: logs_root / eid / "episodes")

    results_root = tmp_path / "results"
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"
    opts = CampaignRunnerOptions(
        output_dir=results_root,
        skip_validate=True,
        skip_figures=True,
        skip_narratives=True,
        skip_repro=True,
        partial_ok=True,
    )
    first = CampaignRunner().run(path, opts)
    assert first.exit_code == 0
    second = CampaignRunner().run(path, CampaignRunnerOptions(**{**opts.__dict__, "resume": True}))
    assert second.exit_code == 0


def test_campaign_config_error_unknown_strategy():
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"
    cfg = load_campaign_config(path)
    with pytest.raises(CampaignConfigError):
        cfg.to_experiment_configs(only_strategy="nonexistent")


@pytest.mark.slow
def test_campaign_writes_steps_csv_and_narratives(tmp_path, monkeypatch):
    import mrf.logging.paths as paths

    logs_root = tmp_path / "logs" / "experiments"
    logs_root.mkdir(parents=True)
    monkeypatch.setattr(paths, "experiments_root", lambda: logs_root)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: logs_root / eid)
    monkeypatch.setattr(paths, "experiment_episodes_dir", lambda eid: logs_root / eid / "episodes")

    results_root = tmp_path / "results"
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"

    result = CampaignRunner().run(
        path,
        CampaignRunnerOptions(
            output_dir=results_root,
            skip_validate=True,
            skip_figures=True,
            skip_repro=True,
            partial_ok=True,
        ),
    )
    assert result.exit_code == 0
    episodes = list((logs_root / "tiny_office_campaign_test" / "episodes").glob("*/"))
    assert episodes
    for ep in episodes:
        assert (ep / "steps.csv").is_file()
        assert (ep / "narrative.md").is_file()
        assert (ep / "episode_explanation.md").is_file()
        assert (ep / "narrative.md").read_text(encoding="utf-8").strip()


def test_deep_chain_freeze_campaign_includes_dqn():
    cfg = load_campaign_config(
        "experiments/dissertation/EXP04_Deep_Reinforcement_Learning/deep_chain_v1_obs_v2.yaml"
    )
    strategies = {job[0] for e in cfg.to_experiment_configs() for job in e.iter_episode_jobs()}
    assert "dqn" in strategies
