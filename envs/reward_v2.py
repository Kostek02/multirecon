"""V2 reward decomposition — intrinsic information gain + mission belief."""

from __future__ import annotations

from dataclasses import dataclass

from envs.action import Action, ActionType
from envs.belief.entropy import entropy_delta
from envs.belief.belief_state import BeliefState
from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from envs.reward import RewardBreakdown, compute_reward as compute_reward_v1
from mrf.config import Scenario


@dataclass(frozen=True)
class RewardBreakdownV2:
    intrinsic_info: float
    extrinsic_mission: float
    extrinsic_facts: float
    efficiency: float
    cost: float
    redundancy: float
    stop_bonus: float
    detection: float
    total: float

    def to_v1_breakdown(self) -> RewardBreakdown:
        """Map to v1 logging shape for compatibility."""
        return RewardBreakdown(
            information=self.extrinsic_facts + self.intrinsic_info + self.extrinsic_mission,
            cost=self.cost,
            redundancy=self.redundancy,
            pivot=0.0,
            total=self.total,
            milestone=self.stop_bonus,
            voi_stop=0.0,
        )


def _profile_weights(scenario: Scenario) -> dict[str, float]:
    defaults = {
        "alpha": 1.0,
        "beta": 5.0,
        "lambda_cost": 0.0,  # budget-only cost by default (no double penalty)
        "gamma": 0.5,
        "stop_bonus_correct": 2.0,
        "stop_penalty_premature": -2.0,
        "stop_bonus_late": -0.5,
        "epsilon_min": 0.01,
    }
    raw = scenario.ground_truth.get("reward_v2_weights", {})
    if isinstance(raw, dict):
        defaults.update({k: float(v) for k, v in raw.items()})
    return defaults


def compute_reward_v2(
    *,
    scenario: Scenario,
    action: Action,
    new_hosts: int,
    new_services: int,
    subnets_unlocked: int,
    blocked: bool,
    belief_before: BeliefState | None,
    belief_after: BeliefState | None,
    reachability: ReachabilityState | None,
    mission_sufficiency_step: int | None,
    steps: int,
) -> RewardBreakdownV2:
    """V2 reward: intrinsic ΔH + mission progress; cost logged not subtracted by default."""
    weights = _profile_weights(scenario)
    profile = scenario.reward_profile

    intrinsic = 0.0
    if belief_before is not None and belief_after is not None:
        delta_h = entropy_delta(belief_before, belief_after)
        intrinsic = weights["alpha"] * delta_h

    mission_before = belief_before.mission_probability if belief_before else 0.0
    mission_after = belief_after.mission_probability if belief_after else 0.0
    extrinsic_mission = weights["beta"] * max(mission_after - mission_before, 0.0)

    v1 = compute_reward_v1(
        scenario=scenario,
        action=action,
        new_hosts=new_hosts,
        new_services=new_services,
        subnets_unlocked=subnets_unlocked,
        blocked=blocked,
    )
    extrinsic_facts = v1.information + v1.pivot if profile != "reward_v2_voi_only" else 0.0
    if profile == "reward_v2_extrinsic_only":
        intrinsic = 0.0
        extrinsic_mission = 0.0

    cost = float(action.cost(scenario)) if action.type is not ActionType.STOP else 0.0
    cost_penalty = -weights["lambda_cost"] * cost

    redundancy = 0.0
    if (
        not blocked
        and action.type is not ActionType.STOP
        and intrinsic <= weights["epsilon_min"]
        and new_hosts == 0
        and new_services == 0
        and subnets_unlocked == 0
    ):
        redundancy = -weights["gamma"]

    stop_bonus = 0.0
    threshold = scenario.objective_spec.confidence_threshold
    if action.type is ActionType.STOP:
        if mission_after >= threshold:
            stop_bonus = weights["stop_bonus_correct"]
        else:
            stop_bonus = weights["stop_penalty_premature"]
    elif mission_after >= threshold:
        stop_bonus = weights["stop_bonus_late"]

    total = (
        intrinsic
        + extrinsic_mission
        + extrinsic_facts
        + cost_penalty
        + redundancy
        + stop_bonus
    )
    efficiency = round(intrinsic / max(cost, 1), 6) if cost else 0.0
    return RewardBreakdownV2(
        intrinsic_info=intrinsic,
        extrinsic_mission=extrinsic_mission,
        extrinsic_facts=extrinsic_facts,
        efficiency=efficiency,
        cost=cost,
        redundancy=redundancy,
        stop_bonus=stop_bonus,
        detection=0.0,
        total=total,
    )
