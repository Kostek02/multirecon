"""Benchmark validation coverage for all canonical scenarios."""

from __future__ import annotations

import pytest

from mrf.benchmark.validate import validate_benchmark
from mrf.config import load_scenario_by_id

_SCENARIOS = (
    "tiny_office",
    "small_office",
    "budget_pressure_v1",
    "pivot_ambiguity",
    "scan_tradeoff",
    "stopping_voi",
)


@pytest.mark.parametrize("scenario_id", _SCENARIOS)
def test_benchmark_validation_all_scenarios(scenario_id: str):
    result = validate_benchmark(load_scenario_by_id(scenario_id))
    assert result.passed, f"{scenario_id}: {result.errors}"
