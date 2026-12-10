# Import strategy modules so @register_strategy runs at package load.
import strategy.heuristic  # noqa: F401
import strategy.human  # noqa: F401
import strategy.no_recon  # noqa: F401
import strategy.q_learning  # noqa: F401
import strategy.dqn  # noqa: F401
import strategy.voi_greedy  # noqa: F401

from mrf.strategy.registry import get_strategy, register_strategy, strategy_names

__all__ = ["get_strategy", "register_strategy", "run_episode", "strategy_names"]


def __getattr__(name: str):
    if name == "run_episode":
        from mrf.strategy.runner import run_episode

        return run_episode
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
