"""Tests for Information Dependency Reconnaissance Framework (IDRF)."""

from __future__ import annotations

from pathlib import Path

import pytest

from envs.action import Action, ActionType, validate_action
from envs.episode import step
from envs.multirecon_env import MultiReconEnv
from envs.state import EnvState
from envs.voi.engine import compute_action_voi, score_legal_actions
from mrf.config import load_scenario, load_scenario_by_id
from mrf.benchmark.oracle_derive import derive_oracle_path


@pytest.fixture
def id_scenario():
    return load_scenario_by_id("information_dependency_v1")


def test_information_dependency_scenario_validates(id_scenario):
    assert id_scenario.uses_information_dependencies
    assert len(id_scenario.knowledge_catalogue) == 3
    assert id_scenario.information_unlocks[0].id == "unlock_corp_subnet"


def test_corp_subnet_blocked_until_env_file(id_scenario):
    state = EnvState.initial(id_scenario)
    err = validate_action(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="corp"),
        state,
        id_scenario,
    )
    assert err is not None
    assert "not reachable" in err


def test_env_file_unlocks_corp_subnet(id_scenario):
    state = EnvState.initial(id_scenario)
    fixture = (
        Path(__file__).resolve().parents[1]
        / "scenarios/information_dependency_v1/fixtures/information_dependency_v1_dmz_service_scan.xml"
    )
    result = step(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        state=state,
        scenario=id_scenario,
        xml_path=fixture,
    )
    assert result.metadata["blocked"] is False
    assert "env_file" in result.metadata.get("knowledge_objects_revealed", [])
    assert "unlock_corp_subnet" in result.metadata.get("information_unlocks_fired", [])
    assert "corp" in state.reachability.reachable_subnets


def test_pivot_app01_blocked_without_database_hostname(id_scenario):
    state = EnvState.initial(id_scenario)
    dmz_fixture = (
        Path(__file__).resolve().parents[1]
        / "scenarios/information_dependency_v1/fixtures/information_dependency_v1_dmz_service_scan.xml"
    )
    step(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        state=state,
        scenario=id_scenario,
        xml_path=dmz_fixture,
    )
    state.knowledge.discovered_hosts["10.20.2.21"] = {"ports": []}
    err = validate_action(Action(type=ActionType.PIVOT, target_host="app01"), state, id_scenario)
    assert err is not None
    assert "prerequisites" in err


def test_full_idg_oracle_path(id_scenario):
    state = EnvState.initial(id_scenario)
    base = Path(__file__).resolve().parents[1] / "scenarios/information_dependency_v1/fixtures"
    actions = [
        (Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"), base / "information_dependency_v1_dmz_service_scan.xml"),
        (Action(type=ActionType.SERVICE_SCAN, target_subnet="corp"), base / "information_dependency_v1_corp_service_scan.xml"),
        (Action(type=ActionType.PIVOT, target_host="app01"), None),
        (Action(type=ActionType.SERVICE_SCAN, target_subnet="ops"), base / "information_dependency_v1_ops_service_scan.xml"),
        (Action(type=ActionType.STOP), None),
    ]
    for action, xml_path in actions:
        result = step(action, state=state, scenario=id_scenario, xml_path=xml_path)
        assert result.metadata.get("invalid") is not True, result.metadata.get("error")
    assert state.knowledge.has_knowledge_object("env_file")
    assert state.knowledge.has_knowledge_object("database_hostname")
    assert "mysql" in state.knowledge.discovered_services.get("10.20.3.31", set())


def test_stopping_voi_unchanged_backward_compat():
    scenario = load_scenario_by_id("stopping_voi")
    assert not scenario.uses_information_dependencies
    state = EnvState.initial(scenario)
    dmz = Path(__file__).resolve().parents[1] / "scenarios/stopping_voi/fixtures/stopping_voi_dmz_scan.xml"
    step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"), state=state, scenario=scenario, xml_path=dmz)
    err = validate_action(Action(type=ActionType.PIVOT, target_host="jump01"), state, scenario)
    assert err is None


def test_voi_favours_dmz_scan_when_env_file_pending(id_scenario):
    state = EnvState.initial(id_scenario)
    assert state.belief is not None
    dmz = compute_action_voi(
        state.belief,
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        id_scenario,
        knowledge=state.knowledge,
    )
    corp = compute_action_voi(
        state.belief,
        Action(type=ActionType.SERVICE_SCAN, target_subnet="corp"),
        id_scenario,
        knowledge=state.knowledge,
    )
    assert dmz.voi > corp.voi


def test_oracle_includes_information_steps(id_scenario):
    steps = derive_oracle_path(id_scenario)
    actions = [s.action for s in steps]
    assert actions.count("service_scan") >= 2
    assert "pivot" in actions
    assert steps[0].facts_gained and "env_file" in steps[0].facts_gained[0] or any(
        "env_file" in f for f in steps[0].facts_gained
    )


def test_multirecon_env_information_dependency_episode(tmp_path):
    env = MultiReconEnv(
        scenario_id="information_dependency_v1",
        logs_root=tmp_path,
        log_runs=False,
        seed=0,
    )
    env.reset()
    env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
    assert "corp" in env.state.reachability.reachable_subnets
    env.close()
