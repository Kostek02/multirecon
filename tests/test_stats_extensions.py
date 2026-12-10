"""Tests for statistical rigour extensions (WP9)."""

from __future__ import annotations

import pytest

scipy = pytest.importorskip("scipy")

from mrf.analysis.stats import paired_bootstrap_ci, power_mde_estimate, _welch_pairwise


def test_paired_bootstrap_ci() -> None:
    before = [1.0, 2.0, 3.0, 4.0, 5.0]
    after = [1.5, 2.5, 3.5, 4.5, 5.5]
    result = paired_bootstrap_ci(before, after, n_resamples=500)
    assert result["n"] == 5
    assert result["mean_diff"] == 0.5
    assert result["ci_low"] <= result["mean_diff"] <= result["ci_high"]


def test_power_mde_underpowered() -> None:
    result = power_mde_estimate({"a": 5, "b": 5})
    assert result["adequate_for_confirmatory"] is False


def test_welch_pairwise() -> None:
    grouped = {"a": [1.0, 2.0, 3.0, 4.0], "b": [2.0, 3.0, 4.0, 5.0]}
    pairs = _welch_pairwise(grouped)
    assert len(pairs) == 1
    assert pairs[0]["test"] == "welch_t"
