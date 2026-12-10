"""Tests for reward engine."""

from envs.action import Action, ActionType
from envs.reward import compute_reward
from mrf.config import load_scenario


def test_reward_for_new_host_and_service():
    scenario = load_scenario()
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    reward = compute_reward(
        scenario=scenario,
        action=action,
        new_hosts=1,
        new_services=1,
        subnets_unlocked=0,
        blocked=False,
    )
    assert reward.information == 15.0  # 10 + 5
    assert reward.cost == 3.0
    assert reward.total == 12.0


def test_redundancy_penalty():
    scenario = load_scenario()
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    reward = compute_reward(
        scenario=scenario,
        action=action,
        new_hosts=0,
        new_services=0,
        subnets_unlocked=0,
        blocked=False,
    )
    assert reward.redundancy == -2.0
    assert reward.total == -5.0  # -3 cost + -2 redundancy


def test_pivot_unlock_bonus():
    scenario = load_scenario()
    action = Action(type=ActionType.PIVOT, target_host="jump01")
    reward = compute_reward(
        scenario=scenario,
        action=action,
        new_hosts=0,
        new_services=0,
        subnets_unlocked=1,
        blocked=False,
    )
    assert reward.pivot == 20.0
    assert reward.information == 15.0  # new_subnet weight
    assert reward.cost == 2.0
