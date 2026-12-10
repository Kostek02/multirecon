"""Tests for knowledge state (FP-4)."""

from envs.knowledge_state import KnowledgeState, filter_parsed_to_known_hosts


def test_filter_parsed_to_known_hosts_drops_phantoms():
    parsed = [
        {"host": "10.10.10.10", "services": ["ssh"], "ports": []},
        {"host": "10.10.10.99", "services": [], "ports": []},
    ]
    kept, filtered = filter_parsed_to_known_hosts(parsed, {"10.10.10.10"})
    assert filtered == 1
    assert len(kept) == 1
    assert kept[0]["host"] == "10.10.10.10"


def test_update_from_parsed_adds_hosts_and_services():
    state = KnowledgeState()
    parsed = [
        {"host": "10.10.10.10", "services": ["ssh"], "ports": [{"port": 22, "service": "ssh"}]},
        {"host": "10.10.10.11", "services": ["ftp"], "ports": [{"port": 21, "service": "ftp"}]},
    ]
    new_facts = state.update_from_parsed(parsed)
    assert new_facts == 6
    assert state.host_count() == 2
    assert state.service_count() == 2


def test_update_is_idempotent():
    state = KnowledgeState()
    entry = {"host": "10.10.10.10", "services": ["ssh"], "ports": [{"port": 22, "service": "ssh"}]}
    assert state.update_from_parsed([entry]) == 3
    assert state.update_from_parsed([entry]) == 0
