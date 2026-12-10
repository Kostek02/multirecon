"""Myopic Value of Information engine (V2)."""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import TYPE_CHECKING

from envs.action import Action, ActionType, valid_actions
from envs.belief.belief_state import BeliefState
from envs.belief.entropy import belief_entropy, entropy_delta
from envs.belief.update import update_belief_from_scan
from envs.information_dependency import (
    hosts_bearing_knowledge,
    pending_unlock_requirements,
    unlock_value_for_object,
)
from envs.state import EnvState
from mrf.config import Scenario

if TYPE_CHECKING:
    from envs.knowledge_state import KnowledgeState


@dataclass(frozen=True)
class VoIScore:
    action_key: str
    expected_info_gain: float
    cost: int
    voi: float


def _action_key(action: Action) -> str:
    return f"{action.type.value}:{action.target_subnet}:{action.target_host}"


def _simulate_scan_update(
    belief: BeliefState,
    scenario: Scenario,
    action: Action,
    rng: random.Random,
) -> BeliefState:
    """Sample one-step belief update for VoI estimation."""
    model = scenario.observation_model
    if model.enabled and rng.random() < model.scan_failure_p:
        return belief
    # Optimistic: assume one unknown host/service may be detected
    parsed: list[dict] = []
    for ip, p in belief.host_existence.items():
        if p < 0.9 and rng.random() < model.detection_p if model.enabled else 1.0:
            svcs = list(belief.service_presence.get(ip, {}).keys())[:1]
            parsed.append({"host": ip, "services": svcs})
            break
    if not parsed and belief.host_existence:
        ip = next(iter(belief.host_existence))
        parsed.append({"host": ip, "services": []})
    return update_belief_from_scan(belief, parsed, scenario=scenario)


def _downstream_unlock_bonus(
    action: Action,
    scenario: Scenario,
    knowledge: "KnowledgeState | None",
) -> float:
    """Myopic bonus for actions that may satisfy pending information dependencies."""
    if knowledge is None or not scenario.uses_information_dependencies:
        return 0.0
    if action.type is not ActionType.SERVICE_SCAN or not action.target_subnet:
        return 0.0
    pending = pending_unlock_requirements(scenario, knowledge)
    if not pending:
        return 0.0
    bonus = 0.0
    for obj_id in pending:
        carriers = hosts_bearing_knowledge(scenario, obj_id)
        if not carriers:
            continue
        subnet_hosts = {h.ip for h in scenario.hosts if h.subnet == action.target_subnet}
        if set(carriers) & subnet_hosts:
            bonus += unlock_value_for_object(scenario, obj_id)
    return bonus


def compute_action_voi(
    belief: BeliefState,
    action: Action,
    scenario: Scenario,
    *,
    cost_weight: float = 0.3,
    unlock_weight: float = 0.25,
    n_samples: int = 8,
    rng: random.Random | None = None,
    knowledge: "KnowledgeState | None" = None,
) -> VoIScore:
    """Myopic EIG minus weighted cost plus downstream unlock value."""
    rng = rng or random.Random(0)
    if action.type is ActionType.STOP:
        return VoIScore(_action_key(action), 0.0, 0, 0.0)
    gains: list[float] = []
    for _ in range(n_samples):
        after = _simulate_scan_update(belief, scenario, action, rng)
        gains.append(entropy_delta(belief, after))
    eig = sum(gains) / max(len(gains), 1)
    cost = action.cost(scenario)
    unlock_bonus = _downstream_unlock_bonus(action, scenario, knowledge)
    voi = (
        eig
        + unlock_weight * unlock_bonus
        - cost_weight * cost / max(scenario.action_budget, 1)
    )
    return VoIScore(_action_key(action), round(eig, 6), cost, round(voi, 6))


def score_legal_actions(
    state: EnvState,
    scenario: Scenario,
    *,
    cost_weight: float = 0.3,
    rng: random.Random | None = None,
) -> dict[str, float]:
    """VoI score per legal action."""
    if state.belief is None:
        return {}
    belief = state.belief
    scores: dict[str, float] = {}
    for action in valid_actions(state, scenario):
        vs = compute_action_voi(
            belief,
            action,
            scenario,
            cost_weight=cost_weight,
            rng=rng,
            knowledge=state.knowledge,
        )
        scores[_action_key(action)] = vs.voi
    return scores


def best_action_by_voi(
    state: EnvState,
    scenario: Scenario,
    *,
    cost_weight: float = 0.3,
    rng: random.Random | None = None,
) -> Action | None:
    """Return highest-VoI legal action (excluding STOP unless only option)."""
    legal = valid_actions(state, scenario)
    if not legal:
        return None
    if state.belief is None:
        return legal[0]
    best: Action | None = None
    best_score = float("-inf")
    for action in legal:
        if action.type is ActionType.STOP:
            continue
        vs = compute_action_voi(
            state.belief,
            action,
            scenario,
            cost_weight=cost_weight,
            rng=rng,
            knowledge=state.knowledge,
        )
        if vs.voi > best_score:
            best_score = vs.voi
            best = action
    return best or next((a for a in legal if a.type is ActionType.STOP), legal[0])


def marginal_voi_at_stop(state: EnvState, scenario: Scenario) -> float:
    """VoI of best remaining action at STOP step."""
    if state.belief is None:
        return 0.0
    scores = score_legal_actions(state, scenario)
    non_stop = [v for k, v in scores.items() if not k.startswith("stop:")]
    return max(non_stop) if non_stop else 0.0


def should_stop_by_voi(
    state: EnvState,
    scenario: Scenario,
    *,
    threshold: float = 0.01,
) -> bool:
    """Recommend STOP when max VoI below threshold and mission likely sufficient."""
    if state.belief is None:
        return False
    if state.belief.mission_probability < scenario.objective_spec.confidence_threshold:
        return False
    scores = score_legal_actions(state, scenario)
    non_stop = [v for k, v in scores.items() if not k.startswith("stop:")]
    if not non_stop:
        return True
    return max(non_stop) < threshold
