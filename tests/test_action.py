"""Tests for action definitions."""

from envs.action import Action, ActionType, valid_actions, validate_action
from envs.state import EnvState
from mrf.config import load_scenario


def test_service_scan_valid_on_dmz():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    assert validate_action(action, state, scenario) is None


def test_service_scan_blocked_on_internal():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="internal")
    assert validate_action(action, state, scenario) == "subnet not reachable: internal"


def test_pivot_requires_discovered_host():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.PIVOT, target_host="jump01")
    assert validate_action(action, state, scenario) == "host not discovered: jump01"


def test_pivot_valid_after_discovery():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    state.knowledge.update_from_parsed(
        [{"host": "10.10.1.12", "services": ["ssh"], "ports": [{"port": 22, "service": "ssh"}]}]
    )
    action = Action(type=ActionType.PIVOT, target_host="jump01")
    assert validate_action(action, state, scenario) is None


def test_valid_actions_at_reset():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    actions = valid_actions(state, scenario)

    assert Action(type=ActionType.STOP) in actions
    assert Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz") in actions
    assert Action(type=ActionType.SERVICE_SCAN, target_subnet="internal") not in actions
    assert all(a.type is not ActionType.PIVOT for a in actions)


def test_valid_actions_after_dmz_scan_includes_pivot():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    state.knowledge.update_from_parsed(
        [{"host": "10.10.1.12", "services": ["ssh"], "ports": [{"port": 22, "service": "ssh"}]}]
    )
    actions = valid_actions(state, scenario)

    assert Action(type=ActionType.PIVOT, target_host="jump01") in actions


def test_valid_actions_after_pivot_includes_internal_scans():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    state.knowledge.update_from_parsed(
        [{"host": "10.10.1.12", "services": ["ssh"], "ports": [{"port": 22, "service": "ssh"}]}]
    )
    state.reachability.execute_pivot("jump01", scenario.pivot_targets_for("jump01"))
    actions = valid_actions(state, scenario)

    assert Action(type=ActionType.SERVICE_SCAN, target_subnet="internal") in actions
