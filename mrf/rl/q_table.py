"""Sparse tabular Q-table with action masking.

State keys are observation tuples; updates respect ``valid_actions`` so illegal
pivots/scans never receive credit — aligns training with evaluation masks.
"""

from __future__ import annotations

import random
from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any

from envs.action import Action
from mrf.rl.encoding import action_key, action_to_label


@dataclass
class QTable:
    """Sparse Q(s, a) store keyed by state_key and action_key strings."""

    alpha: float = 0.1
    gamma: float = 0.95
    values: dict[str, dict[str, float]] = field(default_factory=dict)

    def get(self, state: str, action: str) -> float:
        return self.values.get(state, {}).get(action, 0.0)

    def set(self, state: str, action: str, value: float) -> None:
        self.values.setdefault(state, {})[action] = value

    def update(
        self,
        state: str,
        action: str,
        reward: float,
        next_state: str,
        valid_next_actions: list[Action],
    ) -> None:
        """Single-step Q-learning update with max over valid next actions."""
        current = self.get(state, action)
        if valid_next_actions:
            next_keys = [action_key(a) for a in valid_next_actions]
            max_next = max(self.get(next_state, ak) for ak in next_keys)
        else:
            max_next = 0.0
        updated = current + self.alpha * (reward + self.gamma * max_next - current)
        self.set(state, action, updated)

    def greedy_action(self, state: str, valid_actions: list[Action]) -> Action:
        """Select the highest-Q action among valid candidates (ties broken deterministically)."""
        return self.greedy_selection_context(state, valid_actions)["action"]

    def greedy_selection_context(self, state: str, valid_actions: list[Action]) -> dict:
        """Return greedy action plus Q-value context for research logging."""
        if not valid_actions:
            raise ValueError("no valid actions")
        if len(valid_actions) == 1:
            action = valid_actions[0]
            q = self.get(state, action_key(action))
            unseen_state = state not in self.values
            label = action_to_label(action)
            return {
                "action": action,
                "state_key": state,
                "greedy_q": round(q, 4),
                "runner_up_q": round(q, 4),
                "margin": 0.0,
                "ranked_actions": [{"action_key": action_key(action), "action": label, "q": round(q, 4)}],
                "runner_up_action": label,
                "unseen_state": unseen_state,
            }

        scored: list[tuple[float, str, Action]] = []
        for action in sorted(valid_actions, key=action_key):
            ak = action_key(action)
            scored.append((self.get(state, ak), ak, action))
        scored.sort(key=lambda item: (-item[0], item[1]))

        greedy_q = scored[0][0]
        runner_up_q = scored[1][0] if len(scored) > 1 else greedy_q
        ranked = [
            {"action_key": ak, "action": action_to_label(action), "q": round(q, 4)}
            for q, ak, action in scored[: min(8, len(scored))]
        ]
        runner_up_action = action_to_label(scored[1][2]) if len(scored) > 1 else action_to_label(scored[0][2])
        unseen_state = state not in self.values
        return {
            "action": scored[0][2],
            "state_key": state,
            "greedy_q": round(greedy_q, 4),
            "runner_up_q": round(runner_up_q, 4),
            "margin": round(greedy_q - runner_up_q, 4),
            "ranked_actions": ranked,
            "runner_up_action": runner_up_action,
            "unseen_state": unseen_state,
        }

    def epsilon_greedy(
        self,
        state: str,
        valid_actions: list[Action],
        epsilon: float,
        rng: random.Random | None = None,
    ) -> Action:
        """Epsilon-greedy action selection masked to valid actions."""
        if not valid_actions:
            raise ValueError("no valid actions")
        gen = rng or random
        if gen.random() < epsilon:
            return gen.choice(valid_actions)
        return self.greedy_action(state, valid_actions)

    def to_dict(self) -> dict[str, dict[str, float]]:
        return deepcopy(self.values)

    @classmethod
    def from_dict(
        cls,
        data: dict[str, dict[str, float]],
        *,
        alpha: float = 0.1,
        gamma: float = 0.95,
    ) -> QTable:
        return cls(alpha=alpha, gamma=gamma, values=deepcopy(data))

    def state_count(self) -> int:
        return len(self.values)

    def entry_count(self) -> int:
        return sum(len(actions) for actions in self.values.values())
