"""Tests for offline Q-Learning trainer."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest

from mrf.rl.checkpoint import load_checkpoint
from mrf.rl.config import TrainingConfig, load_training_config
from mrf.rl.trainer import train
from strategy.q_learning import QLearningStrategy
from mrf.strategy import run_episode

MINI_TRAINING = Path(__file__).resolve().parent / "fixtures" / "training" / "tiny_office_mini.yaml"


def test_load_training_config():
    config = load_training_config(MINI_TRAINING)
    assert config.id == "tiny_office_qlearning_mini"
    assert config.episodes == 50
    assert config.backend_mode == "offline_fixture"


def test_train_mini_completes(tmp_path: Path):
    config = replace(
        load_training_config(MINI_TRAINING),
        checkpoint_out=tmp_path / "mini.json",
    )
    result = train(config)
    assert result.checkpoint_path.is_file()
    q_table, meta = load_checkpoint(result.checkpoint_path)
    assert q_table.state_count() > 0
    assert meta["training_episodes"] == 50


def test_train_mini_checkpoint_provenance(tmp_path: Path):
    config = replace(
        load_training_config(MINI_TRAINING),
        checkpoint_out=tmp_path / "mini.json",
    )
    train(config)
    _, meta = load_checkpoint(config.checkpoint_out)
    assert meta["provenance"].get("seed") == config.seed
    assert meta["provenance"].get("training_config_sha256")
    assert meta["provenance"].get("scenario_sha256")


def test_trained_checkpoint_runs_episode(tmp_path: Path):
    config = replace(
        load_training_config(MINI_TRAINING),
        checkpoint_out=tmp_path / "eval.json",
    )
    train(config)
    strategy = QLearningStrategy.from_checkpoint(config.checkpoint_out)
    result = run_episode(strategy, logs_root=tmp_path / "episodes", log_runs=False)
    assert result.terminated is True


@pytest.mark.slow
def test_gate_g6_training_100_episodes(tmp_path: Path):
    config = TrainingConfig(
        id="gate_g6_train",
        scenario_id="tiny_office",
        backend_mode="offline_fixture",
        episodes=100,
        seed=42,
        checkpoint_out=tmp_path / "gate_g6.json",
        hyperparameters={
            "alpha": 0.1,
            "gamma": 0.95,
            "epsilon_start": 1.0,
            "epsilon_end": 0.05,
            "epsilon_decay_episodes": 80,
        },
        source_path=MINI_TRAINING,
    )
    result = train(config)
    assert result.episodes == 100
    assert result.entry_count > 0
