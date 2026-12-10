"""Tests for coverage computation."""

from __future__ import annotations

import pytest

from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from envs.state import EnvState
from mrf.config import load_scenario
from mrf.logging.coverage import compute_coverage


def test_coverage_zero_at_episode_start():
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    coverage = compute_coverage(state.knowledge, state.reachability, scenario)
    assert coverage["host"] == 0.0
    assert coverage["service"] == 0.0
    assert coverage["topology"] == 0.5  # dmz only of 2 subnets
    assert coverage["critical"] == 0.0


def test_coverage_increases_after_dmz_discovery():
    scenario = load_scenario()
    knowledge = KnowledgeState()
    knowledge.update_from_parsed(
        [
            {"host": "10.10.1.11", "services": ["http"], "ports": []},
            {"host": "10.10.1.12", "services": ["ssh"], "ports": []},
            {"host": "10.10.1.13", "services": ["http"], "ports": []},
        ]
    )
    reachability = ReachabilityState.from_scenario(scenario)
    coverage = compute_coverage(knowledge, reachability, scenario)
    assert coverage["host"] == 0.75
    assert coverage["service"] > 0.0
    assert coverage["critical"] == 0.0


def test_critical_coverage_when_db_discovered():
    scenario = load_scenario()
    knowledge = KnowledgeState()
    knowledge.update_from_parsed([{"host": "10.10.2.20", "services": ["mysql"], "ports": []}])
    reachability = ReachabilityState.from_scenario(scenario)
    reachability.reachable_subnets.add("internal")
    coverage = compute_coverage(knowledge, reachability, scenario)
    assert coverage["critical"] == 1.0


def test_topology_coverage_reflects_reachable_subnets():
    scenario = load_scenario()
    knowledge = KnowledgeState()
    reachability = ReachabilityState.from_scenario(scenario)
    coverage = compute_coverage(knowledge, reachability, scenario)
    assert coverage["topology"] == 0.5

    reachability.reachable_subnets.add("internal")
    coverage = compute_coverage(knowledge, reachability, scenario)
    assert coverage["topology"] == 1.0


def test_empty_critical_ground_truth_raises():
    from dataclasses import replace

    scenario = load_scenario()
    gt = dict(scenario.ground_truth)
    gt["critical_hosts"] = []
    scenario = replace(scenario, ground_truth=gt)
    knowledge = KnowledgeState()
    reachability = ReachabilityState.from_scenario(scenario)
    with pytest.raises(ValueError, match="critical_hosts must be non-empty"):
        compute_coverage(knowledge, reachability, scenario)
