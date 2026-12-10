"""V2 instrument unit tests."""

from __future__ import annotations

from envs.belief.belief_state import BeliefState
from envs.belief.entropy import belief_entropy, entropy_delta
from envs.belief.update import update_belief_from_scan
from mrf.scenario.loader import load_scenario_by_id


def test_belief_initial_without_oracle():
    scenario = load_scenario_by_id("tiny_office_v2")
    belief = BeliefState.initial(scenario)
    assert belief.host_existence
    assert all(0 < p < 1 for p in belief.host_existence.values())
    assert belief_entropy(belief) > 0


def test_belief_entropy_decreases_on_scan():
    scenario = load_scenario_by_id("tiny_office_v2")
    belief = BeliefState.initial(scenario)
    before = belief_entropy(belief)
    ip = next(iter(belief.host_existence))
    after = update_belief_from_scan(
        belief,
        [{"host": ip, "services": ["http"]}],
        scenario=scenario,
    )
    assert entropy_delta(belief, after) >= 0
    assert belief_entropy(after) <= before


def test_instrument_version_default_v1():
    scenario = load_scenario_by_id("tiny_office")
    assert scenario.instrument_version == "1.0"
    assert not scenario.uses_v2_instrument


def test_instrument_version_v2():
    scenario = load_scenario_by_id("tiny_office_v2")
    assert scenario.uses_v2_instrument
    assert scenario.reward_profile == "reward_v2_mixed"
