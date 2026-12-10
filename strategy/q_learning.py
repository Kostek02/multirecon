"""Q-Learning eval: greedy action from a checkpoint Q-table."""

from __future__ import annotations

from pathlib import Path

from envs.action import Action, valid_actions, valid_actions
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import Scenario
from mrf.rl.checkpoint import load_checkpoint
from mrf.rl.encoding import state_key
from mrf.rl.q_table import QTable
from mrf.strategy.registry import register_strategy
from strategy.base import Strategy


@register_strategy
class QLearningStrategy(Strategy):
    """Load checkpoint; select greedy action over ``valid_actions`` mask."""

    name = "q_learning"

    def __init__(
        self,
        checkpoint_path: Path | str,
        *,
        q_table: QTable | None = None,
        metadata: dict | None = None,
    ) -> None:
        self.checkpoint_path = Path(checkpoint_path)
        if q_table is not None:
            self.q_table = q_table
            self.metadata = dict(metadata or {})
        else:
            self.q_table, self.metadata = load_checkpoint(self.checkpoint_path)

    @classmethod
    def from_checkpoint(cls, checkpoint_path: Path | str) -> QLearningStrategy:
        """Load a strategy from a checkpoint file."""
        return cls(checkpoint_path)

    def select_action(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> Action:
        observation = step_result.observation
        skey = state_key(observation)
        candidates = valid_actions(state, scenario)
        ctx = self.q_table.greedy_selection_context(skey, candidates)
        self._last_selection_context = {
            "state_key": ctx["state_key"],
            "greedy_q": ctx["greedy_q"],
            "runner_up_q": ctx["runner_up_q"],
            "margin": ctx["margin"],
            "ranked_actions": ctx.get("ranked_actions", []),
            "unseen_state": ctx.get("unseen_state", False),
        }
        return ctx["action"]

    def selection_context(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> dict:
        """Return last step Q-selection context for episode logging."""
        return dict(getattr(self, "_last_selection_context", {}))
