"""NoRecon: stop immediately (zero-scan baseline)."""

from __future__ import annotations

from envs.action import Action, ActionType
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import Scenario
from mrf.strategy.registry import register_strategy
from strategy.base import Strategy


@register_strategy
class NoReconStrategy(Strategy):
    """Stop immediately — zero scans; tests H1 (recon vs no-recon) lower bound."""

    name = "no_recon"

    def select_action(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> Action:
        return Action(type=ActionType.STOP)

    def decision_trace_context(self, state: EnvState, scenario: Scenario) -> dict:
        from mrf.logging.decision_trace import build_no_recon_trace

        return build_no_recon_trace(state, scenario)
