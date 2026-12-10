"""Reward calc for recon steps (info gain vs cost, optional VoI/milestone profiles)."""

from __future__ import annotations

from dataclasses import dataclass

from envs.action import Action, ActionType
from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from mrf.config import Scenario


@dataclass(frozen=True)
class RewardBreakdown:
    information: float
    cost: float
    redundancy: float
    pivot: float
    total: float
    milestone: float = 0.0
    voi_stop: float = 0.0


def _reward_profile(scenario: Scenario) -> str:
    profile = scenario.ground_truth.get("reward_profile")
    if isinstance(profile, str):
        return profile
    return "default"


def _critical_milestone_bonus(
    *,
    scenario: Scenario,
    knowledge: KnowledgeState,
    reachability: ReachabilityState | None,
    prev_critical: float,
) -> tuple[float, float]:
    """One-time bonus when critical coverage crosses from <1 to 1."""
    from mrf.logging.coverage import compute_coverage

    cov = compute_coverage(knowledge, reachability, scenario)
    current = float(cov.get("critical", 0.0))
    if prev_critical >= 1.0 or current < 1.0:
        return 0.0, current
    bonus = float(scenario.reward_weights.get("critical_milestone", 50.0))
    return bonus, current


def compute_reward(
    *,
    scenario: Scenario,
    action: Action,
    new_hosts: int,
    new_services: int,
    subnets_unlocked: int,
    blocked: bool,
    knowledge: KnowledgeState | None = None,
    reachability: ReachabilityState | None = None,
    prev_critical_coverage: float = 0.0,
    steps_after_critical: int = 0,
) -> RewardBreakdown:
    """Compute step reward from information gain, costs, and optional VoI shaping."""
    weights = scenario.reward_weights
    profile = _reward_profile(scenario)

    information = (
        new_hosts * weights["new_host"]
        + new_services * weights["new_service"]
        + subnets_unlocked * weights["new_subnet"]
    )
    pivot_bonus = subnets_unlocked * weights["pivot_unlock"] if action.type is ActionType.PIVOT else 0.0

    cost = float(action.cost(scenario)) if action.type is not ActionType.STOP else 0.0

    redundant = (not blocked) and new_hosts == 0 and new_services == 0 and subnets_unlocked == 0
    redundancy = weights["redundancy_penalty"] if redundant and action.type is not ActionType.STOP else 0.0

    milestone = 0.0
    voi_stop = 0.0
    if profile == "voi_v1" and knowledge is not None:
        milestone, _ = _critical_milestone_bonus(
            scenario=scenario,
            knowledge=knowledge,
            reachability=reachability,
            prev_critical=prev_critical_coverage,
        )
        if steps_after_critical > 0 and action.type is not ActionType.STOP:
            voi_stop = float(weights.get("post_critical_step_penalty", -1.0))

    total = information + pivot_bonus - cost + redundancy + milestone + voi_stop
    return RewardBreakdown(
        information=information,
        cost=cost,
        redundancy=redundancy,
        pivot=pivot_bonus,
        milestone=milestone,
        voi_stop=voi_stop,
        total=total,
    )
