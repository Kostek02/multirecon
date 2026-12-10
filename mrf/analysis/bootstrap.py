"""Bootstrap confidence intervals and descriptive statistics (v2)."""

from __future__ import annotations

import random
import statistics
from typing import Any


def bootstrap_ci(
    values: list[float],
    *,
    n_resamples: int = 2000,
    ci: float = 0.95,
    seed: int = 42,
) -> dict[str, float | None]:
    """Percentile bootstrap CI for the mean."""
    clean = [float(v) for v in values if v is not None]
    if not clean:
        return {"mean": None, "median": None, "ci_low": None, "ci_high": None, "n": 0}
    if len(clean) == 1:
        return {
            "mean": round(clean[0], 4),
            "median": round(clean[0], 4),
            "ci_low": round(clean[0], 4),
            "ci_high": round(clean[0], 4),
            "n": 1,
        }

    rng = random.Random(seed)
    means: list[float] = []
    n = len(clean)
    for _ in range(n_resamples):
        sample = [clean[rng.randrange(n)] for _ in range(n)]
        means.append(statistics.mean(sample))
    means.sort()
    alpha = (1.0 - ci) / 2.0
    low_idx = int(alpha * n_resamples)
    high_idx = int((1.0 - alpha) * n_resamples) - 1
    return {
        "mean": round(statistics.mean(clean), 4),
        "median": round(statistics.median(clean), 4),
        "std": round(statistics.stdev(clean), 4) if len(clean) > 1 else 0.0,
        "iqr_low": round(statistics.quantiles(clean, n=4)[0], 4) if len(clean) >= 4 else min(clean),
        "iqr_high": round(statistics.quantiles(clean, n=4)[2], 4) if len(clean) >= 4 else max(clean),
        "ci_low": round(means[max(0, low_idx)], 4),
        "ci_high": round(means[min(n_resamples - 1, high_idx)], 4),
        "n": n,
    }


def summarise_groups(grouped: dict[str, list[float]]) -> dict[str, dict[str, Any]]:
    """Bootstrap CI summary per strategy group."""
    return {strategy: bootstrap_ci(values) for strategy, values in sorted(grouped.items())}
