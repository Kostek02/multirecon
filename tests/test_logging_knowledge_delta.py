"""Tests for knowledge delta builder."""

from __future__ import annotations

from envs.knowledge_state import KnowledgeState
from envs.parser import parse_nmap_xml
from envs.state import EnvState
from mrf.config import load_scenario
from mrf.logging.knowledge_delta import compute_knowledge_delta, snapshot_knowledge

FIXTURE = (
    __import__("pathlib").Path(__file__).resolve().parents[1]
    / "prototype"
    / "fixtures"
    / "tiny_office_dmz_scan.xml"
)


def test_dmz_scan_delta_lists_jump01_with_ssh():
    scenario = load_scenario()
    before = KnowledgeState()
    after = KnowledgeState()
    after.update_from_parsed(parse_nmap_xml(FIXTURE))

    delta = compute_knowledge_delta(before, after, scenario)
    host_ids = {h["id"] for h in delta["new_hosts"]}
    assert "jump01" in host_ids
    services = {(s["host_id"], s["service"]) for s in delta["new_services"]}
    assert ("jump01", "ssh") in services


def test_pivot_delta_lists_subnets_unlocked():
    scenario = load_scenario()
    knowledge = KnowledgeState()
    delta = compute_knowledge_delta(knowledge, knowledge, scenario, subnets_unlocked=["internal"])
    assert delta["subnets_unlocked"] == ["internal"]
    assert delta["new_hosts"] == []
    assert delta["new_services"] == []


def test_redundant_rescan_yields_empty_delta():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    state.knowledge.update_from_parsed(parse_nmap_xml(FIXTURE))
    before = snapshot_knowledge(state.knowledge)
    after = snapshot_knowledge(state.knowledge)
    after.update_from_parsed(parse_nmap_xml(FIXTURE))

    delta = compute_knowledge_delta(before, after, scenario)
    assert delta["new_hosts"] == []
    assert delta["new_services"] == []
