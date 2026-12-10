"""Typed environment step and episode results."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from envs.action import Action
from envs.reward import RewardBreakdown


@dataclass(frozen=True)
class StepResult:
    """Result of one environment step (including reset)."""

    action: Action | None
    observation: list[int] | list[float]
    reward: float
    reward_breakdown: RewardBreakdown
    terminated: bool
    truncated: bool
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class EpisodeResult:
    """Summary of a completed episode."""

    scenario_id: str
    total_reward: float
    step_count: int
    terminated: bool
    truncated: bool
    run_id: str
    metadata: dict[str, Any] = field(default_factory=dict)
