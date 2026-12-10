"""Unified RL training entry point (V2)."""

from __future__ import annotations

from mrf.rl.config import TrainingConfig
from mrf.rl.dqn_trainer import train_dqn
from mrf.rl.trainer import train


def train_unified(config: TrainingConfig, *, log_every: int = 0):
    """Dispatch to tabular Q-learning or DQN based on config.learner."""
    if config.learner == "dqn":
        return train_dqn(config, log_every=log_every)
    return train(config, log_every=log_every)
