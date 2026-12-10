"""MDP kernel for Multi-Recon: step engine, state, parser, observation, reward.

Strategies live in ``strategy/``; logging in ``mrf/logging/``; scan execution in
``mrf/executor/``. All policies interact with the same ``MultiReconEnv`` path.
"""

from envs.types import EpisodeResult, StepResult

__all__ = ["EpisodeResult", "MultiReconEnv", "StepResult"]


def __getattr__(name: str):
    if name == "MultiReconEnv":
        from envs.multirecon_env import MultiReconEnv

        return MultiReconEnv
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
