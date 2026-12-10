"""Human / scripted oracle strategy."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

from envs.action import Action, ActionType, valid_actions
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import Scenario
from mrf.strategy.registry import register_strategy
from strategy.base import Strategy


def _format_action(action: Action) -> str:
    if action.type is ActionType.STOP:
        return "stop"
    if action.type is ActionType.PIVOT:
        return f"pivot target_host={action.target_host}"
    return f"{action.type.value} target_subnet={action.target_subnet}"


@register_strategy
class HumanStrategy(Strategy):
    """Expert reference policy; batch experiments inject scripted actions via YAML."""

    name = "human"

    def __init__(
        self,
        *,
        action_provider: Iterator[Action] | None = None,
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[[str], Any] = print,
        ask_reasoning: bool = True,
    ) -> None:
        self._action_provider = action_provider
        self._input = input_fn
        self._output = output_fn
        self._ask_reasoning = ask_reasoning
        self._oracle_step_index = 0
        self.last_menu_choice_index: int | None = None
        self.last_human_reasoning: str | None = None
        self.last_valid_actions_snapshot: list[str] | None = None

    def select_action(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> Action:
        if self._action_provider is not None:
            self._oracle_step_index += 1
            return next(self._action_provider)

        actions = valid_actions(state, scenario)
        self.last_valid_actions_snapshot = [_format_action(a) for a in actions]
        self._output("\nAvailable actions:")
        for index, action in enumerate(actions, start=1):
            self._output(f"  {index}. {_format_action(action)}")

        while True:
            raw = self._input("Select action: ").strip()
            try:
                choice = int(raw) - 1
            except ValueError:
                choice = -1
            if 0 <= choice < len(actions):
                self.last_menu_choice_index = choice + 1
                chosen = actions[choice]
                break
            self._output("Invalid selection.")

        self.last_human_reasoning = None
        if self._ask_reasoning:
            why = self._input("Why? (optional, Enter to skip): ").strip()
            if why:
                self.last_human_reasoning = why
        return chosen
