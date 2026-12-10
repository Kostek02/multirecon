"""Tests for per-seed scenario overrides."""

from __future__ import annotations

from dataclasses import replace

from mrf.config import load_scenario_by_id
from mrf.scenario.seed_overrides import (
    apply_seed_overrides,
    budget_jitter_delta,
    effective_action_budget,
    seed_override_metadata,
)


def _scenario_with_jitter(scenario_id: str = "budget_pressure_v1"):
    """Kept scenario plus injected budget_jitter (no cliff scenarios in submission tree)."""
    scenario = load_scenario_by_id(scenario_id)
    assert scenario.benchmark is not None
    bench = replace(scenario.benchmark, family_knobs={"budget_jitter": [-1, 0, 1]})
    return replace(scenario, benchmark=bench)


def test_budget_jitter_cycles_by_seed():
    scenario = _scenario_with_jitter()
    assert scenario.action_budget == 13
    assert budget_jitter_delta(scenario, 1) == -1
    assert budget_jitter_delta(scenario, 2) == 0
    assert budget_jitter_delta(scenario, 3) == 1
    assert budget_jitter_delta(scenario, 4) == -1


def test_effective_budget_applied():
    scenario = _scenario_with_jitter()
    assert effective_action_budget(scenario, 1) == 12
    assert effective_action_budget(scenario, 3) == 14
    adjusted = apply_seed_overrides(scenario, 3)
    assert adjusted.action_budget == 14
    assert adjusted.id == scenario.id


def test_no_jitter_returns_base_scenario():
    scenario = load_scenario_by_id("tiny_office")
    assert apply_seed_overrides(scenario, 5) is scenario


def test_seed_override_metadata():
    scenario = _scenario_with_jitter()
    meta = seed_override_metadata(scenario, 2)
    assert meta == {}
    meta = seed_override_metadata(scenario, 1)
    assert meta["budget_delta"] == -1
    assert meta["effective_action_budget"] == 12
