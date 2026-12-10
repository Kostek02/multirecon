"""Live replication acceptance evaluation against offline baseline."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def evaluate_live_acceptance(
    offline_summary_path: Path,
    live_summary_path: Path,
    *,
    critical_coverage_delta_max: float = 0.05,
    step_count_delta_max: float = 2.0,
    strategies: tuple[str, ...] = ("heuristic", "q_learning"),
) -> dict[str, Any]:
    """Compare live vs offline strategy means; return pass/fail per strategy."""
    offline = json.loads(offline_summary_path.read_text(encoding="utf-8"))
    live = json.loads(live_summary_path.read_text(encoding="utf-8"))
    results: dict[str, Any] = {"passed": True, "strategies": {}}

    for strategy in strategies:
        off = offline.get("strategies", {}).get(strategy)
        on = live.get("strategies", {}).get(strategy)
        if not off or not on:
            results["strategies"][strategy] = {
                "passed": False,
                "reason": "missing strategy in offline or live summary",
            }
            results["passed"] = False
            continue

        crit_delta = abs(
            on["coverage"]["critical_mean"] - off["coverage"]["critical_mean"]
        )
        step_delta = abs(on["cost"]["step_count_mean"] - off["cost"]["step_count_mean"])
        passed = (
            crit_delta <= critical_coverage_delta_max
            and step_delta <= step_count_delta_max
        )
        results["strategies"][strategy] = {
            "passed": passed,
            "critical_coverage_delta": round(crit_delta, 4),
            "step_count_delta": round(step_delta, 4),
            "thresholds": {
                "critical_coverage_delta_max": critical_coverage_delta_max,
                "step_count_delta_max": step_count_delta_max,
            },
        }
        if not passed:
            results["passed"] = False

    return results
