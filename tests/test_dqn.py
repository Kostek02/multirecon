"""Tests for DQN strategy and checkpoint round-trip."""

from __future__ import annotations

import pytest

torch = pytest.importorskip("torch")

from envs.action import Action, ActionType, valid_actions
from envs.multirecon_env import MultiReconEnv
from envs.state import EnvState
from mrf.config import load_scenario_by_id
from mrf.rl.config import load_training_config
from mrf.rl.dqn_agent import DQNAgent
from mrf.rl.dqn_checkpoint import load_dqn_checkpoint, save_dqn_checkpoint
from strategy.dqn import DQNStrategy


def test_dqn_agent_selects_legal_action() -> None:
    scenario = load_scenario_by_id("tiny_office")
    agent = DQNAgent(scenario, observation_encoder="obs_v2", hidden_dim=32)
    state = EnvState.initial(scenario)
    env = MultiReconEnv(scenario_id="tiny_office", log_runs=False, observation_encoder="obs_v2")
    try:
        result = env.reset()
        candidates = valid_actions(env.state, scenario)
        action = agent.select_action(result.observation, candidates, epsilon=0.0, rng=__import__("random").Random(0))
        assert action in candidates
    finally:
        env.close()


def test_dqn_checkpoint_roundtrip(tmp_path) -> None:
    scenario = load_scenario_by_id("tiny_office")
    agent = DQNAgent(scenario, observation_encoder="obs_v2", hidden_dim=32)
    ckpt = tmp_path / "test_dqn.json"
    save_dqn_checkpoint(
        ckpt,
        agent=agent,
        scenario_id="tiny_office",
        hyperparameters={"hidden_dim": 32, "gamma": 0.95},
        training_episodes=10,
        seed=1,
        observation_encoder="obs_v2",
    )
    loaded_agent, meta = load_dqn_checkpoint(ckpt, scenario=scenario)
    assert meta["observation_encoder"] == "obs_v2"
    strategy = DQNStrategy.from_checkpoint(ckpt)
    env = MultiReconEnv(scenario_id="tiny_office", log_runs=False, observation_encoder="obs_v2")
    try:
        result = env.reset()
        action = strategy.select_action(result, env.state, scenario)
        assert action in valid_actions(env.state, scenario)
    finally:
        env.close()
    assert loaded_agent.obs_dim == agent.obs_dim


def test_dqn_training_smoke(tmp_path) -> None:
    config_path = tmp_path / "train.yaml"
    ckpt = tmp_path / "dqn.json"
    config_path.write_text(
        f"""
training:
  id: smoke_dqn
  scenario_id: tiny_office
  backend_mode: offline_fixture
  learner: dqn
  observation_encoder: obs_v2
  episodes: 5
  seed: 1
  checkpoint_out: {ckpt}
  hyperparameters:
    hidden_dim: 32
    buffer_size: 100
    batch_size: 8
    min_buffer_size: 8
    epsilon_decay_episodes: 5
""",
        encoding="utf-8",
    )
    from mrf.rl.dqn_trainer import train_dqn

    cfg = load_training_config(config_path)
    result = train_dqn(cfg)
    assert result.checkpoint_path.is_file()
    assert ckpt.with_suffix(".pt").is_file()
