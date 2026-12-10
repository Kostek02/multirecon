"""Per-episode scenario overrides driven by seed and ``family_knobs``."""

from __future__ import annotations

from dataclasses import replace

from mrf.scenario.schema import Scenario


def budget_jitter_delta(scenario: Scenario, seed: int) -> int:
    """Return the budget delta from ``family_knobs.budget_jitter`` for *seed*."""
    if scenario.benchmark is None or not scenario.benchmark.family_knobs:
        return 0
    jitter = scenario.benchmark.family_knobs.get("budget_jitter")
    if not isinstance(jitter, (list, tuple)) or not jitter:
        return 0
    pattern = tuple(int(x) for x in jitter)
    return pattern[(seed - 1) % len(pattern)]


def effective_action_budget(scenario: Scenario, seed: int) -> int:
    """Resolve action budget after applying seed jitter."""
    delta = budget_jitter_delta(scenario, seed)
    return max(1, scenario.action_budget + delta)


def apply_seed_overrides(scenario: Scenario, seed: int | None) -> Scenario:
    """Return a scenario copy with seed-dependent knobs applied."""
    if seed is None:
        return scenario
    delta = budget_jitter_delta(scenario, seed)
    if delta == 0:
        return scenario
    return replace(scenario, action_budget=effective_action_budget(scenario, seed))


def seed_override_metadata(scenario: Scenario, seed: int | None) -> dict[str, int]:
    """Manifest annotations for applied overrides."""
    if seed is None:
        return {}
    delta = budget_jitter_delta(scenario, seed)
    if delta == 0:
        return {}
    return {
        "budget_delta": delta,
        "base_action_budget": scenario.action_budget,
        "effective_action_budget": effective_action_budget(scenario, seed),
    }
