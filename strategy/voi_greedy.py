"""VoI-greedy heuristic baseline (R8)."""

from __future__ import annotations

from envs.action import Action, ActionType, valid_actions
from envs.state import EnvState
from envs.types import StepResult
from envs.voi.engine import best_action_by_voi, should_stop_by_voi
from mrf.config import Scenario
from mrf.strategy.registry import register_strategy
from strategy.base import Strategy


@register_strategy
class VoIGreedyStrategy(Strategy):
    """Select argmax VoI action; STOP when mission sufficient and marginal VoI low."""

    name = "voi_greedy"

    def __init__(self, *, voi_threshold: float = 0.01, cost_weight: float = 0.3) -> None:
        self.voi_threshold = voi_threshold
        self.cost_weight = cost_weight

    def select_action(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> Action:
        legal = valid_actions(state, scenario)
        if state.scenario.uses_v2_instrument and state.belief is not None:
            if should_stop_by_voi(state, scenario, threshold=self.voi_threshold):
                stop = next((a for a in legal if a.type is ActionType.STOP), None)
                if stop is not None:
                    return stop
            best = best_action_by_voi(state, scenario, cost_weight=self.cost_weight)
            if best is not None:
                return best
        return legal[0] if legal else Action(type=ActionType.STOP)
