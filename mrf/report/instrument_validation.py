"""Instrument calibration report — metric discriminability across strategies."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from mrf.analysis.stats import METRIC_PATHS, _cliffs_delta, _metric_value
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]

CALIBRATION_METRICS = tuple(METRIC_PATHS.keys()) + (
    "policy_divergence_rate",
    "marginal_value_post_critical",
    "action_entropy",
    "budget_utilisation",
)


def _extended_metric_value(metrics: dict[str, Any], metric: str) -> float:
    if metric in METRIC_PATHS:
        return _metric_value(metrics, metric)
    paths = {
        "policy_divergence_rate": ("behaviour", "policy_divergence_rate"),
        "marginal_value_post_critical": ("stopping", "marginal_value_post_critical"),
        "action_entropy": ("behaviour", "action_entropy"),
        "budget_utilisation": ("efficiency", "budget_utilisation"),
    }
    path = paths.get(metric)
    if not path:
        return 0.0
    value: Any = metrics
    for key in path:
        value = value.get(key, 0) if isinstance(value, dict) else 0
    return float(value or 0)


def load_episode_metrics_grouped(experiment_id: str) -> dict[str, list[dict[str, Any]]]:
    root = experiment_dir(experiment_id) / "episodes"
    grouped: dict[str, list[dict[str, Any]]] = {}
    if not root.is_dir():
        return grouped
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        path = ep / "metrics.json"
        if not path.is_file():
            continue
        metrics = json.loads(path.read_text(encoding="utf-8"))
        strategy = metrics.get("strategy") or "unknown"
        grouped.setdefault(strategy, []).append(metrics)
    return grouped


def build_instrument_validation_report(experiment_id: str) -> str:
    grouped = load_episode_metrics_grouped(experiment_id)
    strategies = sorted(grouped)
    lines = [
        f"# Instrument validation — {experiment_id}",
        "",
        "Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.",
        "",
        "| Metric | " + " | ".join(strategies) + " | max |δ| |",
        "| ------ | " + " | ".join(["---:"] * len(strategies)) + " | -----: |",
    ]

    max_deltas: list[tuple[str, float]] = []
    for metric in CALIBRATION_METRICS:
        means = []
        for strategy in strategies:
            rows = grouped[strategy]
            vals = [_extended_metric_value(r, metric) for r in rows]
            means.append(round(sum(vals) / len(vals), 4) if vals else 0.0)

        max_delta = 0.0
        if len(strategies) >= 2:
            for i, sa in enumerate(strategies):
                for sb in strategies[i + 1 :]:
                    va = [_extended_metric_value(r, metric) for r in grouped[sa]]
                    vb = [_extended_metric_value(r, metric) for r in grouped[sb]]
                    max_delta = max(max_delta, abs(_cliffs_delta(va, vb)))
        max_deltas.append((metric, max_delta))
        mean_cells = " | ".join(str(m) for m in means)
        lines.append(f"| {metric} | {mean_cells} | {max_delta:.4f} |")

    lines.extend(["", "## Discrimination summary", ""])
    strong = [m for m, d in sorted(max_deltas, key=lambda x: -x[1]) if d >= 0.33][:5]
    if strong:
        lines.append(f"Strong discriminators (|δ|≥0.33): {', '.join(strong)}")
    else:
        lines.append("No strong discriminators at |δ|≥0.33 — increase n or use construct scenarios.")
    lines.append("")
    return "\n".join(lines)


def write_instrument_validation(experiment_id: str, output_dir: Path | str) -> Path:
    out = Path(output_dir) / "instrument_validation.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_instrument_validation_report(experiment_id), encoding="utf-8")
    return out


def write_metrics_calibration_csv(experiment_id: str, output_dir: Path | str) -> Path:
    grouped = load_episode_metrics_grouped(experiment_id)
    out = Path(output_dir) / "metrics_calibration.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["metric", "strategy", "mean"])
        for metric in CALIBRATION_METRICS:
            for strategy, rows in sorted(grouped.items()):
                vals = [_extended_metric_value(r, metric) for r in rows]
                mean = sum(vals) / len(vals) if vals else 0.0
                writer.writerow([metric, strategy, round(mean, 4)])
    return out
