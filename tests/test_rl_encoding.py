"""Tests for RL state/action encoding."""

from __future__ import annotations

from envs.action import Action, ActionType
from mrf.rl.encoding import action_from_key, action_key, state_key


def test_state_key_stable():
    obs = [0, 1, 0, 2, 3, 1]
    assert state_key(obs) == state_key(list(obs))
    assert state_key(obs) == repr(tuple(obs))


def test_action_key_round_trip_all_types():
    cases = [
        Action(type=ActionType.STOP),
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        Action(type=ActionType.HOST_DISCOVERY, target_subnet="internal"),
        Action(type=ActionType.SUBNET_DISCOVERY, target_subnet="dmz"),
        Action(type=ActionType.PIVOT, target_host="jump01"),
    ]
    for action in cases:
        key = action_key(action)
        restored = action_from_key(key)
        assert restored == action
