"""Strategy lookup by name."""

from __future__ import annotations

from strategy.base import Strategy

_STRATEGY_FACTORIES: dict[str, type[Strategy]] = {}


def register_strategy(strategy_cls: type[Strategy]) -> type[Strategy]:
    """Register a strategy class under its name."""
    _STRATEGY_FACTORIES[strategy_cls.name] = strategy_cls
    return strategy_cls


def get_strategy(name: str) -> Strategy:
    """Instantiate a registered strategy by name."""
    factory = _STRATEGY_FACTORIES.get(name)
    if factory is None:
        known = ", ".join(sorted(_STRATEGY_FACTORIES)) or "(none)"
        raise KeyError(f"unknown strategy: {name!r}; known: {known}")
    return factory()


def strategy_names() -> tuple[str, ...]:
    """Return registered strategy names."""
    return tuple(sorted(_STRATEGY_FACTORIES))
