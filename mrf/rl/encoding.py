"""State and action keys for tabular Q-Learning."""

from __future__ import annotations

import ast

from envs.action import Action, ActionType


def state_key(observation: list[int] | list[float]) -> str:
    """Canonical hashable key from an observation vector."""
    return repr(tuple(observation))


def action_key(action: Action) -> str:
    """Canonical key for a reconnaissance action."""
    return repr((action.type.value, action.target_subnet, action.target_host))


def action_from_key(key: str) -> Action:
    """Reconstruct an Action from an action_key string."""
    parsed = ast.literal_eval(key)
    if not isinstance(parsed, tuple) or len(parsed) != 3:
        raise ValueError(f"invalid action key: {key!r}")
    type_str, target_subnet, target_host = parsed
    return Action(
        type=ActionType(type_str),
        target_subnet=target_subnet,
        target_host=target_host,
    )


def action_to_label(action: Action) -> dict[str, str | None]:
    """Human-readable action label for research logs."""
    return {
        "type": action.type.value,
        "target_subnet": action.target_subnet,
        "target_host": action.target_host,
    }
