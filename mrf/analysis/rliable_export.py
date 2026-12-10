"""Export rliable-compatible score dictionaries for RL benchmark analysis."""

from __future__ import annotations

from typing import Any

import numpy as np


def iqm(values: list[float]) -> float:
    """Interquartile mean — robust central tendency."""
    if not values:
        return 0.0
    arr = np.asarray(values, dtype=float)
    q25, q75 = np.percentile(arr, [25, 75])
    mid = arr[(arr >= q25) & (arr <= q75)]
    return float(np.mean(mid)) if len(mid) else float(np.mean(arr))


def performance_profile(
    scores: dict[str, list[float]],
    thresholds: list[float] | None = None,
) -> dict[str, list[float]]:
    """Fraction of runs exceeding each threshold per algorithm."""
    thresholds = thresholds or [i / 20 for i in range(21)]
    profile: dict[str, list[float]] = {}
    for name, runs in scores.items():
        if not runs:
            profile[name] = [0.0] * len(thresholds)
            continue
        arr = np.asarray(runs, dtype=float)
        profile[name] = [float(np.mean(arr >= t)) for t in thresholds]
    return profile


def probability_of_improvement(
    a: list[float],
    b: list[float],
) -> float:
    """P(score_a > score_b) for paired or unpaired samples."""
    if not a or not b:
        return 0.5
    na, nb = np.asarray(a), np.asarray(b)
    if len(na) == len(nb):
        return float(np.mean(na > nb))
    return float(np.mean(na[:, None] > nb[None, :]))


def export_rliable_scores(
    grouped: dict[str, list[float]],
) -> dict[str, Any]:
    """Summary block for dissertation tables."""
    out: dict[str, Any] = {}
    for name, values in grouped.items():
        out[name] = {
            "mean": float(np.mean(values)) if values else 0.0,
            "iqm": iqm(values),
            "n": len(values),
        }
    return out
