"""V2 reward tests."""

from __future__ import annotations

from envs.action import Action, ActionType
from envs.belief.belief_state import BeliefState
from envs.reward_v2 import compute_reward_v2
from mrf.scenario.loader import load_scenario_by_id


def test_reward_v2_intrinsic_on_belief_change():
    scenario = load_scenario_by_id("tiny_office_v2")
    before = BeliefState.initial(scenario)
    after = before.copy()
    after.host_existence[list(after.host_existence.keys())[0]] = 0.95
    after.refresh_mission_probability(scenario, set(scenario.initial_reachable_subnets))
    rb = compute_reward_v2(
        scenario=scenario,
        action=Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        new_hosts=1,
        new_services=0,
        subnets_unlocked=0,
        blocked=False,
        belief_before=before,
        belief_after=after,
        reachability=None,
        mission_sufficiency_step=None,
        steps=1,
    )
    assert rb.total != 0.0
