"""Train vs holdout degradation analysis for generalisation campaigns."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.analysis.stats import METRIC_PATHS, _metric_value, paired_bootstrap_ci
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _metric_by_seed(experiment_id: str, metric: str) -> dict[str, dict[int, float]]:
    if metric not in METRIC_PATHS:
        raise ValueError(f"unknown metric: {metric!r}")
    episodes_root = experiment_dir(experiment_id) / "episodes"
    grouped: dict[str, dict[int, float]] = {}
    if not episodes_root.is_dir():
        return grouped
    for episode_path in sorted(p for p in episodes_root.iterdir() if p.is_dir()):
        metrics_path = episode_path / "metrics.json"
        manifest_path = episode_path / "manifest.json"
        if not metrics_path.is_file() or not manifest_path.is_file():
            continue
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        strategy = metrics.get("strategy") or manifest.get("strategy") or "unknown"
        seed = manifest.get("seed")
        if seed is None:
            continue
        grouped.setdefault(strategy, {})[int(seed)] = _metric_value(metrics, metric)
    return grouped


def _paired_values(
    train_by_seed: dict[int, float],
    holdout_by_seed: dict[int, float],
) -> tuple[list[float], list[float]]:
    shared = sorted(set(train_by_seed) & set(holdout_by_seed))
    return (
        [train_by_seed[s] for s in shared],
        [holdout_by_seed[s] for s in shared],
    )


def build_holdout_degradation(
    *,
    campaign_id: str,
    train_scenario: str,
    holdout_scenarios: tuple[str, ...],
    metrics: tuple[str, ...] = ("step_count", "critical_coverage"),
) -> dict[str, Any]:
    """Compare train vs holdout slices per learner (paired by seed)."""
    train_exp = campaign_id
    report: dict[str, Any] = {
        "campaign_id": campaign_id,
        "train_scenario": train_scenario,
        "holdout_scenarios": list(holdout_scenarios),
        "slices": {},
    }
    train_metrics = {m: _metric_by_seed(train_exp, m) for m in metrics}
    for holdout in holdout_scenarios:
        holdout_exp = f"{campaign_id}__{holdout}"
        holdout_metrics = {m: _metric_by_seed(holdout_exp, m) for m in metrics}
        slice_report: dict[str, Any] = {"learners": {}}
        learners = sorted(set(train_metrics[metrics[0]]) | set(holdout_metrics[metrics[0]]))
        for learner in learners:
            learner_report: dict[str, Any] = {}
            has_data = False
            for metric in metrics:
                before, after = _paired_values(
                    train_metrics[metric].get(learner, {}),
                    holdout_metrics[metric].get(learner, {}),
                )
                if not before:
                    continue
                has_data = True
                learner_report[metric] = {
                    "train_mean": round(sum(before) / len(before), 4),
                    "holdout_mean": round(sum(after) / len(after), 4),
                    "paired_bootstrap": paired_bootstrap_ci(before, after),
                }
            if has_data:
                slice_report["learners"][learner] = learner_report
        report["slices"][holdout] = slice_report
    return report


def write_holdout_analysis(
    campaign_dir: Path | str,
    *,
    campaign_id: str,
    train_scenario: str,
    holdout_scenarios: tuple[str, ...],
) -> Path | None:
    if not holdout_scenarios:
        return None
    root = Path(campaign_dir)
    report = build_holdout_degradation(
        campaign_id=campaign_id,
        train_scenario=train_scenario,
        holdout_scenarios=holdout_scenarios,
    )
    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    json_path = reports / "holdout_degradation.json"
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Holdout degradation analysis",
        "",
        f"**Train:** `{train_scenario}` (`{campaign_id}`)",
        "",
    ]
    for holdout, slice_data in report["slices"].items():
        lines.append(f"## Holdout: `{holdout}`")
        lines.append("")
        lines.append("| Learner | Metric | Train mean | Holdout mean | Δ (holdout−train) | 95% CI |")
        lines.append("| ------- | ------ | ---------- | ------------ | ----------------- | ------ |")
        for learner, metrics in slice_data.get("learners", {}).items():
            for metric, detail in metrics.items():
                boot = detail.get("paired_bootstrap") or {}
                mean_diff = boot.get("mean_diff")
                ci_lo = boot.get("ci_low")
                ci_hi = boot.get("ci_high")
                ci = (
                    f"[{ci_lo}, {ci_hi}]"
                    if ci_lo is not None and ci_hi is not None
                    else "—"
                )
                lines.append(
                    f"| {learner} | {metric} | {detail.get('train_mean')} | "
                    f"{detail.get('holdout_mean')} | {mean_diff} | {ci} |"
                )
        lines.append("")
    md_path = reports / "holdout_degradation.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return md_path
