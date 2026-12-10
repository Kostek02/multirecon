"""Experience replay buffer for DQN training."""

from __future__ import annotations

import random
from collections import deque
from dataclasses import dataclass


@dataclass(frozen=True)
class Transition:
    """One environment transition for DQN."""

    obs: list[float]
    action_feat: list[float]
    reward: float
    next_obs: list[float]
    next_action_feats: tuple[list[float], ...]
    done: bool


class ReplayBuffer:
    """Fixed-capacity uniform replay buffer."""

    def __init__(self, capacity: int = 10_000) -> None:
        self.capacity = capacity
        self._buffer: deque[Transition] = deque(maxlen=capacity)

    def __len__(self) -> int:
        return len(self._buffer)

    def push(self, transition: Transition) -> None:
        self._buffer.append(transition)

    def sample(self, batch_size: int) -> list[Transition]:
        if batch_size > len(self._buffer):
            batch_size = len(self._buffer)
        return random.sample(list(self._buffer), batch_size)
