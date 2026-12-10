"""Shannon entropy over factored Bernoulli belief slots."""

from __future__ import annotations

import math

from envs.belief.belief_state import BeliefState


def _binary_entropy(p: float) -> float:
    p = min(max(p, 0.0), 1.0)
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -(p * math.log2(p) + (1.0 - p) * math.log2(1.0 - p))


def belief_entropy(belief: BeliefState) -> float:
    """Total entropy over host-existence and service-presence Bernoulli slots."""
    total = 0.0
    for p in belief.host_existence.values():
        total += _binary_entropy(p)
    for services in belief.service_presence.values():
        for p in services.values():
            total += _binary_entropy(p)
    return round(total, 6)


def entropy_delta(before: BeliefState, after: BeliefState) -> float:
    """Positive when uncertainty decreased (information gained)."""
    return round(belief_entropy(before) - belief_entropy(after), 6)
