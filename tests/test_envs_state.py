"""Tests for envs/ state projection (reachability, observation)."""

from envs.knowledge_state import KnowledgeState
from envs.observation import knowledge_to_observation, observation_size
from envs.reachability import ReachabilityState
from mrf.config import load_scenario


def test_initial_dmz_only():
    r = ReachabilityState()
    assert r.can_scan_subnet("dmz")
    assert not r.can_scan_subnet("internal")


def test_pivot_unlocks_internal():
    scenario = load_scenario()
    r = ReachabilityState.from_scenario(scenario)
    assert r.can_pivot("jump01", ["internal"], host_discovered=True)
    unlocked = r.execute_pivot("jump01", ["internal"])
    assert unlocked == ["internal"]
    assert r.can_scan_subnet("internal")
    assert r.execute_pivot("jump01", ["internal"]) == []


def test_observation_vector_shape_and_flags():
    scenario = load_scenario()
    state = KnowledgeState()
    state.update_from_parsed(
        [{"host": "10.10.1.12", "services": ["ssh"], "ports": [{"port": 22, "service": "ssh"}]}]
    )
    reach = ReachabilityState.from_scenario(scenario)
    obs = knowledge_to_observation(state, scenario, reach)
    assert len(obs) == observation_size(scenario)
    assert obs[0] == 1  # ssh
    assert obs[1] == 0  # http
    assert obs[3] == 1  # host_count
    assert obs[4] == 1  # service_count
    assert obs[5] == 1  # reachable subnets (dmz only)
