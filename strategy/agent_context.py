"""Agent-visible context for policy decisions (V2 API boundary)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from envs.action import Action
from envs.state import EnvState
from envs.types import StepResult


@dataclass(frozen=True)
class AgentContext:
    """Everything a policy may use for decisions — no oracle scenario fields."""

    step_result: StepResult
    state: EnvState
    legal_actions: tuple[Action, ...]
    observation_encoder: str = "obs_v1"
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def observation(self) -> list[int] | list[float]:
        return self.step_result.observation

    @property
    def belief(self):
        return self.state.belief

    @property
    def uses_v2(self) -> bool:
        return self.state.scenario.uses_v2_instrument
