"""Tests for pivot_requires_role scenario flag."""

from envs.action import Action, ActionType, validate_action
from envs.state import EnvState
from mrf.config import load_scenario_by_id


def _state_with_host(scenario, host_id: str) -> EnvState:
    state = EnvState.initial(scenario)
    host = scenario.hosts_by_id[host_id]
    state.knowledge.discovered_hosts[host.ip] = {"address": host.ip}
    return state


def test_small_office_rejects_pivot_on_distractor():
    scenario = load_scenario_by_id("small_office")
    assert scenario.pivot_requires_role
    state = _state_with_host(scenario, "ftp01")
    action = Action(type=ActionType.PIVOT, target_host="ftp01")
    error = validate_action(action, state, scenario)
    assert error is not None
    assert "pivot" in error.lower()


def test_small_office_allows_pivot_on_jump01():
    scenario = load_scenario_by_id("small_office")
    state = _state_with_host(scenario, "jump01")
    action = Action(type=ActionType.PIVOT, target_host="jump01")
    assert validate_action(action, state, scenario) is None
