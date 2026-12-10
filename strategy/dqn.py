"""DQN eval: greedy action from a checkpoint network."""

from __future__ import annotations

from pathlib import Path

from envs.action import Action, valid_actions
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import Scenario, load_scenario_by_id
from mrf.rl.dqn_agent import DQNAgent
from mrf.rl.dqn_checkpoint import load_dqn_checkpoint
from mrf.strategy.registry import register_strategy
from strategy.base import Strategy


@register_strategy
class DQNStrategy(Strategy):
    """Load DQN checkpoint; select greedy action over ``valid_actions`` mask."""

    name = "dqn"

    def __init__(
        self,
        checkpoint_path: Path | str,
        *,
        agent: DQNAgent | None = None,
        metadata: dict | None = None,
    ) -> None:
        self.checkpoint_path = Path(checkpoint_path)
        self._seen_obs: set[str] = set()
        if agent is not None:
            self.agent = agent
            self.metadata = dict(metadata or {})
        else:
            scenario_id = None
            if self.checkpoint_path.is_file():
                import json

                payload = json.loads(self.checkpoint_path.read_text(encoding="utf-8"))
                scenario_id = payload.get("scenario_id")
            scenario = load_scenario_by_id(scenario_id) if scenario_id else load_scenario_by_id("tiny_office")
            self.agent, self.metadata = load_dqn_checkpoint(self.checkpoint_path, scenario=scenario)

    @classmethod
    def from_checkpoint(cls, checkpoint_path: Path | str) -> DQNStrategy:
        return cls(checkpoint_path)

    def select_action(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> Action:
        observation = step_result.observation
        obs_key = repr(tuple(observation))
        unseen = obs_key not in self._seen_obs
        self._seen_obs.add(obs_key)
        candidates = valid_actions(state, scenario)
        action = self.agent.select_action(observation, candidates, epsilon=0.0, rng=__import__("random").Random(0))
        ctx = self.agent.selection_context_dict()
        ctx["unseen_state"] = unseen
        ctx["value_estimate"] = ctx.get("greedy_q")
        self._last_selection_context = ctx
        return action

    def selection_context(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> dict:
        return dict(getattr(self, "_last_selection_context", {}))
