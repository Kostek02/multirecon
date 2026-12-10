"""Tests for tabular Q-table."""

from __future__ import annotations

import random

from envs.action import Action, ActionType
from mrf.rl.checkpoint import load_checkpoint, save_checkpoint
from mrf.rl.encoding import action_key, state_key
from mrf.rl.q_table import QTable


def test_q_table_update_and_greedy():
    table = QTable(alpha=0.5, gamma=0.9)
    s0 = state_key([0, 0, 0, 0, 0, 1])
    s1 = state_key([1, 0, 0, 1, 0, 1])
    stop = Action(type=ActionType.STOP)
    scan = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    a_stop = action_key(stop)
    a_scan = action_key(scan)

    table.update(s0, a_scan, reward=10.0, next_state=s1, valid_next_actions=[stop])
    table.update(s0, a_stop, reward=0.0, next_state=s1, valid_next_actions=[stop])

    chosen = table.greedy_action(s0, [stop, scan])
    assert chosen == scan


def test_greedy_respects_mask():
    table = QTable()
    s0 = state_key([0, 0, 0, 0, 0, 1])
    stop = Action(type=ActionType.STOP)
    scan = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    table.set(s0, action_key(scan), 100.0)
    table.set(s0, action_key(stop), 0.0)

    # Mask excludes high-Q scan — must pick stop
    chosen = table.greedy_action(s0, [stop])
    assert chosen == stop


def test_epsilon_greedy_explores():
    table = QTable()
    s0 = state_key([0, 0, 0, 0, 0, 1])
    stop = Action(type=ActionType.STOP)
    scan = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    table.set(s0, action_key(scan), 100.0)
    rng = random.Random(0)
    actions = {table.epsilon_greedy(s0, [stop, scan], epsilon=1.0, rng=rng) for _ in range(20)}
    assert stop in actions and scan in actions


def test_checkpoint_round_trip(tmp_path):
    table = QTable(alpha=0.2, gamma=0.8)
    s0 = state_key([0, 1, 0, 1, 2, 1])
    a0 = action_key(Action(type=ActionType.STOP))
    table.set(s0, a0, 3.5)

    path = save_checkpoint(
        tmp_path / "ckpt.json",
        q_table=table,
        scenario_id="tiny_office",
        hyperparameters={"alpha": 0.2, "gamma": 0.8, "epsilon_start": 1.0},
        training_episodes=42,
    )
    loaded, meta = load_checkpoint(path)
    assert loaded.get(s0, a0) == 3.5
    assert loaded.alpha == 0.2
    assert loaded.gamma == 0.8
    assert meta["scenario_id"] == "tiny_office"
    assert meta["training_episodes"] == 42
