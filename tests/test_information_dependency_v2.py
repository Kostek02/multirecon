"""IDRF v2 — two sequential unlocks + pivot knowledge gate."""

from __future__ import annotations

from pathlib import Path

import pytest

from envs.action import Action, ActionType, validate_action
from envs.episode import step
from envs.state import EnvState
from mrf.benchmark.oracle_derive import derive_oracle_path
from mrf.benchmark.validate import validate_benchmark
from mrf.config import load_scenario_by_id

_BASE = Path(__file__).resolve().parents[1] / "scenarios/information_dependency_v2/fixtures"


@pytest.fixture
def id2():
    return load_scenario_by_id("information_dependency_v2")


def test_id2_validates(id2):
    assert id2.uses_information_dependencies
    assert len(id2.hosts_by_ip) == 16
    assert len(id2.information_unlocks) == 2
    result = validate_benchmark(id2)
    assert result.passed
    assert not result.errors


def test_id2_ops_blocked_until_both_unlocks(id2):
    state = EnvState.initial(id2)
    assert validate_action(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="corp"), state, id2
    ) is not None
    assert validate_action(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="ops"), state, id2
    ) is not None
    assert validate_action(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="secure"), state, id2
    ) is not None


def test_id2_env_file_unlocks_corp_only(id2):
    state = EnvState.initial(id2)
    result = step(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        state=state,
        scenario=id2,
        xml_path=_BASE / "information_dependency_v2_dmz_service_scan.xml",
    )
    assert "env_file" in result.metadata.get("knowledge_objects_revealed", [])
    assert "unlock_corp_subnet" in result.metadata.get("information_unlocks_fired", [])
    assert "corp" in state.reachability.reachable_subnets
    assert "ops" not in state.reachability.reachable_subnets


def test_id2_second_unlock_opens_ops(id2):
    state = EnvState.initial(id2)
    step(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        state=state,
        scenario=id2,
        xml_path=_BASE / "information_dependency_v2_dmz_service_scan.xml",
    )
    result = step(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="corp"),
        state=state,
        scenario=id2,
        xml_path=_BASE / "information_dependency_v2_corp_service_scan.xml",
    )
    assert "database_hostname" in result.metadata.get("knowledge_objects_revealed", [])
    assert "unlock_ops_subnet" in result.metadata.get("information_unlocks_fired", [])
    assert "ops" in state.reachability.reachable_subnets
    assert "secure" not in state.reachability.reachable_subnets


def test_id2_pivot_blocked_without_ops_token(id2):
    state = EnvState.initial(id2)
    for sn in ("dmz", "corp"):
        step(
            Action(type=ActionType.SERVICE_SCAN, target_subnet=sn),
            state=state,
            scenario=id2,
            xml_path=_BASE / f"information_dependency_v2_{sn}_service_scan.xml",
        )
    # ops reachable but bastion not scanned → no ops_token
    state.knowledge.discovered_hosts["10.30.3.31"] = {"ports": []}
    err = validate_action(Action(type=ActionType.PIVOT, target_host="bastion01"), state, id2)
    assert err is not None
    assert "prerequisites" in err


def test_id2_full_chain_reaches_critical(id2):
    state = EnvState.initial(id2)
    path = [
        ("dmz", "service_scan"),
        ("corp", "service_scan"),
        ("ops", "service_scan"),
        (None, "pivot"),
        ("secure", "service_scan"),
        (None, "stop"),
    ]
    for subnet, kind in path:
        if kind == "pivot":
            action = Action(type=ActionType.PIVOT, target_host="bastion01")
            xml = None
        elif kind == "stop":
            action = Action(type=ActionType.STOP)
            xml = None
        else:
            action = Action(type=ActionType.SERVICE_SCAN, target_subnet=subnet)
            xml = _BASE / f"information_dependency_v2_{subnet}_service_scan.xml"
        result = step(action, state=state, scenario=id2, xml_path=xml)
        assert result.metadata.get("invalid") is not True, result.metadata.get("error")
    assert state.knowledge.has_knowledge_object("env_file")
    assert state.knowledge.has_knowledge_object("database_hostname")
    assert state.knowledge.has_knowledge_object("ops_token")
    assert "mysql" in state.knowledge.discovered_services.get("10.30.4.41", set())
    assert "secure" in state.reachability.reachable_subnets


def test_id2_oracle_is_multi_step(id2):
    steps = derive_oracle_path(id2)
    assert len(steps) >= 6
    actions = [s.action for s in steps]
    assert actions.count("service_scan") >= 4
    assert "pivot" in actions
    assert actions[-1] == "stop"
