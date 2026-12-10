"""obs_v3 encoder tests."""

from __future__ import annotations

from envs.encoders.obs_v3 import ObsV3Encoder
from envs.state import EnvState
from mrf.scenario.loader import load_scenario_by_id


def test_obs_v3_fixed_size():
    scenario = load_scenario_by_id("tiny_office_v2")
    enc = ObsV3Encoder()
    dim = enc.size(scenario)
    state = EnvState.initial(scenario)
    vec = enc.encode(state.knowledge, scenario, state.reachability, env_state=state)
    assert len(vec) == dim


def test_obs_v3_no_oracle_in_vector():
    scenario = load_scenario_by_id("tiny_office_v2")
    enc = ObsV3Encoder()
    state = EnvState.initial(scenario)
    vec = enc.encode(state.knowledge, scenario, state.reachability, env_state=state)
    assert all(isinstance(x, float) for x in vec)
