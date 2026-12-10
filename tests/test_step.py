"""Tests for FP-10 one-step loop (envs.episode)."""

from pathlib import Path

from envs.episode import step, step_scan
from envs.state import EnvState
from mrf.config import load_scenario

FIXTURE = Path(__file__).resolve().parents[1] / "prototype" / "fixtures" / "two_host_scan.xml"
TINY_OFFICE_DMZ = (
    Path(__file__).resolve().parents[1]
    / "scenarios"
    / "tiny_office"
    / "fixtures"
    / "tiny_office_dmz_scan.xml"
)


def test_step_scan_updates_observation():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    result = step_scan(xml_path=FIXTURE, state=state, scenario=scenario)
    assert result.metadata["blocked"] is False
    assert result.metadata["new_facts"] >= 2
    assert result.observation[3] == 2  # host_count index


def test_step_scan_blocked_on_internal():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    result = step_scan(xml_path=FIXTURE, state=state, scenario=scenario, target_subnet="internal")
    assert result.metadata["blocked"] is True
    assert result.metadata["new_facts"] == 0


def test_tiny_office_dmz_scan_finds_ssh_on_jump01():
    from envs.action import Action, ActionType

    scenario = load_scenario()
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    result = step(action, state=state, scenario=scenario, xml_path=TINY_OFFICE_DMZ)
    assert result.metadata["blocked"] is False
    assert "10.10.1.12" in result.metadata["hosts"]
    assert result.observation[0] == 1  # ssh discovered
