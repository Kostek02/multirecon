"""Tests for experiment YAML configuration."""

from __future__ import annotations

from pathlib import Path

import pytest

from envs.action import ActionType
from mrf.campaign.config import load_campaign_config
from mrf.experiment.config import ExperimentConfigError, load_experiment_config
from mrf.logging.paths import experiment_dir, experiment_episodes_dir

REPO_ROOT = Path(__file__).resolve().parents[1]
TINY_OFFICE_SMOKE = REPO_ROOT / "experiments" / "campaigns" / "smoke" / "tiny_office_smoke.yaml"


def _offline_experiment_config():
    camp = load_campaign_config(TINY_OFFICE_SMOKE)
    return camp.to_experiment_configs()[0]


def test_load_tiny_office_smoke_config():
    config = _offline_experiment_config()
    assert config.id == "tiny_office_smoke"
    assert config.scenario_id == "tiny_office"
    assert config.backend_mode == "offline_fixture"
    assert len(config.runs) == 4


def test_iter_episode_jobs():
    config = _offline_experiment_config()
    jobs = config.iter_episode_jobs()
    assert len(jobs) == 4  # one seed per strategy
    strategies = {j[0] for j in jobs}
    assert strategies == {"no_recon", "heuristic", "human", "q_learning"}


def test_scripted_human_actions_parsed():
    config = _offline_experiment_config()
    human = next(spec for spec in config.runs if spec.strategy == "human")
    assert len(human.scripted) == 1
    actions = human.scripted[0].actions
    assert actions[0].type is ActionType.SERVICE_SCAN
    assert actions[1].type is ActionType.PIVOT
    assert actions[-1].type is ActionType.STOP


def test_experiment_path_helpers():
    assert experiment_dir("exp_test").name == "exp_test"
    assert experiment_episodes_dir("exp_test").name == "episodes"


def test_missing_experiment_id(tmp_path: Path):
    path = tmp_path / "bad.yaml"
    path.write_text("experiment:\n  scenario_id: tiny_office\n  runs: []\n")
    with pytest.raises(ExperimentConfigError):
        load_experiment_config(path)


def test_run_requires_seeds_or_scripted(tmp_path: Path):
    path = tmp_path / "bad.yaml"
    path.write_text(
        "experiment:\n  id: x\n  runs:\n    - strategy: heuristic\n",
        encoding="utf-8",
    )
    with pytest.raises(ExperimentConfigError):
        load_experiment_config(path)


def test_q_learning_requires_checkpoint(tmp_path: Path):
    path = tmp_path / "bad.yaml"
    path.write_text(
        "experiment:\n  id: x\n  runs:\n    - strategy: q_learning\n      seeds: [1]\n",
        encoding="utf-8",
    )
    with pytest.raises(ExperimentConfigError):
        load_experiment_config(path)


def test_q_learning_checkpoint_parsed():
    matrix = Path(__file__).resolve().parent / "fixtures" / "experiments" / "tiny_office_matrix_mini.yaml"
    config = load_experiment_config(matrix)
    q_learning = next(spec for spec in config.runs if spec.strategy == "q_learning")
    assert q_learning.checkpoint is not None
    assert q_learning.checkpoint.is_file()
    jobs = config.iter_episode_jobs()
    assert len(jobs) == 7
    q_jobs = [j for j in jobs if j[0] == "q_learning"]
    assert len(q_jobs) == 2
    assert all(j[3] == q_learning.checkpoint for j in q_jobs)


def test_live_backend_mode_parsed():
    config = load_campaign_config(
        REPO_ROOT / "experiments" / "dissertation" / "EXP08_Sim_To_Real" / "small_office.yaml"
    )
    assert "live" in config.backends
