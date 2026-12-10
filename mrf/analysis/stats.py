"""Inferential statistics on experiment logs (Kruskal-Wallis, Mann-Whitney, Cliff's delta).

Fails when strategy groups are identical (e.g. homogeneous live validation subset).
Use a full experiment matrix for dissertation inferential claims.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.analysis.bootstrap import bootstrap_ci, summarise_groups
from mrf.analysis.rliable_export import iqm, performance_profile, probability_of_improvement
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]

try:
    from scipy import stats
except ImportError:  # pragma: no cover - optional at import time
    stats = None  # type: ignore[assignment]

PRIMARY_INFERENTIAL_METRICS: tuple[str, ...] = (
    "step_count",
    "regret_vs_oracle_steps",
    "total_info_gain",
    "info_gain_per_cost",
)

MATCHED_COVERAGE_THRESHOLD = 0.95

ANALYSIS_SCHEMA_VERSION = "2.0"

METRIC_PATHS: dict[str, tuple[str, ...]] = {
    "critical_coverage": ("coverage", "critical"),
    "host_coverage": ("coverage", "host"),
    "service_coverage": ("coverage", "service"),
    "facts_per_action": ("efficiency", "facts_per_action"),
    "step_count": ("cost", "step_count"),
    "steps_after_critical": ("stopping", "steps_after_critical"),
    "exploitation_success": ("downstream_utility", "success"),
    "regret_vs_oracle_steps": ("stopping", "regret_vs_oracle_steps"),
    "policy_divergence_rate": ("behaviour", "policy_divergence_rate"),
    "marginal_value_post_critical": ("stopping", "marginal_value_post_critical"),
    "belief_entropy_at_stop": ("stopping", "belief_entropy_at_stop"),
    "marginal_voi_at_stop": ("stopping", "marginal_voi_at_stop"),
    "budget_utilisation": ("efficiency", "budget_utilisation"),
    "total_info_gain": ("information", "total_info_gain"),
    "info_gain_per_cost": ("information", "info_gain_per_cost"),
    "steps_after_sufficiency": ("stopping", "steps_after_sufficiency"),
    "mission_sufficiency_rate": ("stopping", "mission_sufficiency_rate"),
    "knowledge_objects_revealed": ("idrf", "knowledge_objects_revealed"),
    "information_unlocks_fired": ("idrf", "information_unlocks_fired"),
    "unlock_latency": ("idrf", "unlock_latency"),
    "unlock_efficiency": ("idrf", "unlock_efficiency"),
}


def _require_scipy() -> None:
    if stats is None:
        raise ImportError("scipy is required for statistical analysis; install with: pip install scipy")


def _metric_value(metrics: dict[str, Any], metric: str) -> float:
    path = METRIC_PATHS[metric]
    value: Any = metrics
    for key in path:
        if not isinstance(value, dict):
            value = None
            break
        value = value.get(key)
    if metric == "total_info_gain" and value is None:
        value = (metrics.get("information") or {}).get("cumulative_information_gain")
    if metric == "info_gain_per_cost" and value is None:
        info = (metrics.get("information") or {}).get("total_info_gain")
        if info is None:
            info = (metrics.get("information") or {}).get("cumulative_information_gain")
        cost = (metrics.get("cost") or {}).get("total_action_cost")
        if info is not None and cost is not None:
            value = float(info) / max(float(cost), 1)
    if metric == "exploitation_success":
        return 1.0 if value else 0.0
    if value is None:
        return float("nan")
    return float(value)


def _episode_passes_coverage_gate(metrics: dict[str, Any], threshold: float) -> bool:
    cov = (metrics.get("coverage") or {}).get("critical")
    if cov is None:
        return False
    return float(cov) >= threshold


def load_episode_metric_values(
    experiment_id: str,
    metric: str = "critical_coverage",
    *,
    matched_coverage_threshold: float | None = None,
) -> dict[str, list[float]]:
    """Load per-episode metric values grouped by strategy."""
    if metric not in METRIC_PATHS:
        raise ValueError(f"unknown metric: {metric!r}")

    root = experiment_dir(experiment_id)
    episodes_root = root / "episodes"
    if not episodes_root.is_dir():
        raise FileNotFoundError(f"experiment episodes not found: {episodes_root}")

    grouped: dict[str, list[float]] = {}
    for episode_path in sorted(p for p in episodes_root.iterdir() if p.is_dir()):
        metrics_path = episode_path / "metrics.json"
        if not metrics_path.is_file():
            continue
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        if matched_coverage_threshold is not None and not _episode_passes_coverage_gate(
            metrics, matched_coverage_threshold
        ):
            continue
        strategy = metrics.get("strategy") or "unknown"
        grouped.setdefault(strategy, []).append(_metric_value(metrics, metric))
    return grouped


def _welch_pairwise(grouped: dict[str, list[float]]) -> list[dict[str, Any]]:
    """Welch's t-test for pairwise comparisons (parametric secondary)."""
    _require_scipy()
    strategies = sorted(grouped)
    pairs: list[dict[str, Any]] = []
    for i, left in enumerate(strategies):
        for right in strategies[i + 1 :]:
            x, y = grouped[left], grouped[right]
            if len(x) < 2 or len(y) < 2:
                continue
            statistic, p_value = stats.ttest_ind(x, y, equal_var=False)
            pairs.append(
                {
                    "left": left,
                    "right": right,
                    "statistic": float(statistic),
                    "p_value": float(p_value),
                    "test": "welch_t",
                }
            )
    return pairs


def paired_bootstrap_ci(
    before: list[float],
    after: list[float],
    *,
    n_resamples: int = 2000,
    ci: float = 0.95,
) -> dict[str, Any]:
    """Paired bootstrap CI on mean difference (train vs holdout)."""
    import random

    if len(before) != len(after) or not before:
        return {"mean_diff": None, "ci_low": None, "ci_high": None, "n": 0}
    diffs = [a - b for a, b in zip(after, before)]
    mean_diff = sum(diffs) / len(diffs)
    rng = random.Random(42)
    boot: list[float] = []
    n = len(diffs)
    for _ in range(n_resamples):
        sample = [diffs[rng.randrange(n)] for _ in range(n)]
        boot.append(sum(sample) / n)
    boot.sort()
    alpha = (1 - ci) / 2
    lo_idx = int(alpha * len(boot))
    hi_idx = int((1 - alpha) * len(boot)) - 1
    return {
        "mean_diff": round(mean_diff, 4),
        "ci_low": round(boot[lo_idx], 4),
        "ci_high": round(boot[hi_idx], 4),
        "n": n,
        "ci_level": ci,
    }


def power_mde_estimate(
    group_sizes: dict[str, int],
    *,
    alpha: float = 0.05,
    target_power: float = 0.8,
) -> dict[str, Any]:
    """Rough MDE guidance for two-group Mann-Whitney (descriptive planning aid)."""
    sizes = sorted(group_sizes.values())
    if len(sizes) < 2:
        return {"note": "need at least two groups", "min_n": sizes[0] if sizes else 0}
    n_min = sizes[0]
    # Rule-of-thumb: n>=30 per group for medium effects under stochastic tier
    adequate = n_min >= 30
    return {
        "min_group_n": n_min,
        "target_power": target_power,
        "alpha": alpha,
        "adequate_for_confirmatory": adequate,
        "guidance": (
            "Confirmatory stochastic tier requires n≥30 per strategy "
            "(protocol confirmatory_v2_0_0)."
        ),
    }


def _is_descriptive_only(experiment_id: str) -> tuple[bool, str]:
    """Detect deterministic-tier experiments where inferential claims must be suppressed."""
    exp_path = experiment_dir(experiment_id) / "experiment.json"
    if not exp_path.is_file():
        return False, ""
    doc = json.loads(exp_path.read_text(encoding="utf-8"))
    if doc.get("observation_encoder") == "obs_v1":
        scenario_id = doc.get("scenario_id", "")
        scenario_path = _REPO_ROOT / "scenarios" / scenario_id / "scenario.yaml"
        if scenario_path.is_file():
            import yaml

            raw = yaml.safe_load(scenario_path.read_text(encoding="utf-8"))
            obs = (raw.get("scenario") or {}).get("observation_model") or {}
            if not obs.get("enabled"):
                return True, "deterministic_tier: observation_model disabled"
    grouped = load_episode_metric_values(experiment_id, metric="critical_coverage")
    all_values = [v for values in grouped.values() for v in values]
    if len(set(all_values)) <= 1:
        return True, "identical_outcomes: all groups share one value"
    return False, ""


def _cliffs_delta(x: list[float], y: list[float]) -> float:
    if not x or not y:
        return 0.0
    greater = sum(1 for a in x for b in y if a > b)
    less = sum(1 for a in x for b in y if a < b)
    return round((greater - less) / (len(x) * len(y)), 4)


def _vargha_delaney_a12(x: list[float], y: list[float]) -> float:
    """Vargha-Delaney A₁₂ — probability x > y (stochastic superiority)."""
    if not x or not y:
        return 0.5
    greater = sum(1 for a in x for b in y if a > b)
    equal = sum(1 for a in x for b in y if a == b)
    return round((greater + 0.5 * equal) / (len(x) * len(y)), 4)


def _pairwise_tests(
    grouped: dict[str, list[float]],
    *,
    alpha: float,
) -> list[dict[str, Any]]:
    _require_scipy()
    strategies = sorted(grouped)
    pairs: list[dict[str, Any]] = []
    comparisons = 0
    for i, left in enumerate(strategies):
        for right in strategies[i + 1 :]:
            comparisons += 1
            x = grouped[left]
            y = grouped[right]
            if len(x) < 2 or len(y) < 2:
                pairs.append(
                    {
                        "left": left,
                        "right": right,
                        "insufficient_samples": True,
                    }
                )
                continue
            statistic, p_value = stats.mannwhitneyu(x, y, alternative="two-sided")
            p_float = float(p_value)
            if p_float != p_float:  # NaN
                p_float = 1.0
            pairs.append(
                {
                    "left": left,
                    "right": right,
                    "statistic": float(statistic),
                    "p_value": p_float,
                    "p_value_adjusted": None,
                    "significant": None,
                    "cliffs_delta": _cliffs_delta(x, y),
                    "vargha_delaney_a12": _vargha_delaney_a12(x, y),
                }
            )

    if comparisons > 0:
        raw_p = [p["p_value"] for p in pairs if p.get("p_value") is not None]
        if raw_p:
            adjusted = stats.false_discovery_control(raw_p, method="bh")
            idx = 0
            for pair in pairs:
                if pair.get("p_value") is None:
                    continue
                pair["p_value_adjusted"] = float(adjusted[idx])
                pair["significant"] = bool(adjusted[idx] <= alpha)
                idx += 1
    return pairs


def _compute_limitations(grouped: dict[str, list[float]]) -> dict[str, Any]:
    """Flag design constraints that weaken inferential claims."""
    flags: list[str] = []
    details: list[dict[str, Any]] = []

    for strategy, values in sorted(grouped.items()):
        if len(values) < 2:
            flags.append(f"underpowered_group:{strategy}")
            details.append(
                {
                    "strategy": strategy,
                    "n": len(values),
                    "issue": "insufficient samples for reliable pairwise comparison",
                }
            )
        elif len(set(values)) == 1:
            flags.append(f"identical_distribution:{strategy}")
            details.append(
                {
                    "strategy": strategy,
                    "n": len(values),
                    "value": values[0],
                    "issue": "deterministic or homogeneous outcomes — inferential tests may be vacuous",
                }
            )

    if len(grouped) >= 2:
        sizes = sorted(len(v) for v in grouped.values())
        if sizes and sizes[0] < 5:
            flags.append("underpowered_comparisons")
            details.append(
                {
                    "issue": "at least one strategy group has n<5 — Mann-Whitney power is limited",
                    "min_group_size": sizes[0],
                }
            )

    human_n = len(grouped.get("human", []))
    if human_n and human_n < 5:
        flags.append("human_oracle_underpowered")
        details.append(
            {
                "issue": "human strategy uses scripted oracle with small n — not a population study (H4)",
                "human_n": human_n,
            }
        )

    return {
        "flags": sorted(set(flags)),
        "details": details,
        "guidance": (
            "Treat Kruskal-Wallis / Mann-Whitney as exploratory when flags are present. "
            "Deterministic strategies replicated with fixed seeds do not estimate sampling variance."
        ),
    }


def _kruskal_wallis(grouped: dict[str, list[float]]) -> dict[str, Any]:
    """Kruskal-Wallis with degenerate-case handling (all values identical)."""
    all_values = [v for values in grouped.values() for v in values]
    if len(set(all_values)) <= 1:
        return {
            "statistic": 0.0,
            "p_value": 1.0,
            "significant": False,
            "degenerate": True,
            "note": "all groups identical — test not applicable",
        }
    try:
        kw_statistic, kw_p_value = stats.kruskal(*[grouped[s] for s in sorted(grouped)])
    except ValueError:
        return {
            "statistic": 0.0,
            "p_value": 1.0,
            "significant": False,
            "degenerate": True,
            "note": "kruskal failed — identical distributions across groups",
        }
    return {
        "statistic": float(kw_statistic),
        "p_value": float(kw_p_value),
        "significant": False,  # filled by caller with alpha
        "degenerate": False,
    }


def analyse_experiment(
    experiment_id: str,
    *,
    metric: str = "critical_coverage",
    alpha: float = 0.05,
    write: bool = True,
    matched_coverage_threshold: float | None = None,
) -> dict[str, Any]:
    """Run non-parametric analysis for one metric across strategies."""
    _require_scipy()
    grouped = load_episode_metric_values(
        experiment_id,
        metric=metric,
        matched_coverage_threshold=matched_coverage_threshold,
    )
    if len(grouped) < 2:
        result: dict[str, Any] = {
            "schema_version": ANALYSIS_SCHEMA_VERSION,
            "experiment_id": experiment_id,
            "metric": metric,
            "alpha": alpha,
            "matched_coverage_threshold": matched_coverage_threshold,
            "skipped": True,
            "reason": "fewer than two strategy groups after filters",
            "group_sizes": {strategy: len(values) for strategy, values in sorted(grouped.items())},
        }
        if write:
            out = experiment_dir(experiment_id) / f"analysis_{metric}.json"
            out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return result

    samples = [values for values in grouped.values() if len(values) >= 1]
    if len(samples) < 2:
        result = {
            "schema_version": ANALYSIS_SCHEMA_VERSION,
            "experiment_id": experiment_id,
            "metric": metric,
            "alpha": alpha,
            "matched_coverage_threshold": matched_coverage_threshold,
            "skipped": True,
            "reason": "insufficient samples for analysis",
            "group_sizes": {strategy: len(values) for strategy, values in sorted(grouped.items())},
        }
        if write:
            out = experiment_dir(experiment_id) / f"analysis_{metric}.json"
            out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return result

    clean_grouped = {
        strategy: [v for v in values if v == v]  # drop NaN
        for strategy, values in grouped.items()
    }
    limitations = _compute_limitations(clean_grouped)
    descriptive_only, descriptive_reason = _is_descriptive_only(experiment_id)
    all_values = [v for values in clean_grouped.values() for v in values]
    suppress_nhst = len(set(all_values)) <= 1 or descriptive_only

    kw = _kruskal_wallis(clean_grouped) if not suppress_nhst else {
        "statistic": 0.0,
        "p_value": 1.0,
        "significant": False,
        "degenerate": True,
        "note": "NHST suppressed — deterministic or identical outcomes",
    }

    result: dict[str, Any] = {
        "schema_version": ANALYSIS_SCHEMA_VERSION,
        "experiment_id": experiment_id,
        "metric": metric,
        "alpha": alpha,
        "matched_coverage_threshold": matched_coverage_threshold,
        "group_sizes": {strategy: len(values) for strategy, values in sorted(clean_grouped.items())},
        "group_means": {
            strategy: round(sum(values) / len(values), 4) if values else 0.0
            for strategy, values in sorted(clean_grouped.items())
        },
        "bootstrap_ci": summarise_groups(clean_grouped),
        "descriptive_only": descriptive_only,
        "descriptive_only_reason": descriptive_reason,
        "power_mde": power_mde_estimate({s: len(v) for s, v in clean_grouped.items()}),
        "welch_pairwise": [] if suppress_nhst else _welch_pairwise(clean_grouped),
        "kruskal_wallis": {
            **{k: v for k, v in kw.items() if k != "significant"},
            "significant": bool(kw["p_value"] <= alpha) if not kw.get("degenerate") else False,
            "suppressed": suppress_nhst,
        },
        "pairwise_mann_whitney": [] if suppress_nhst else _pairwise_tests(clean_grouped, alpha=alpha),
        "limitations": limitations,
    }

    if write:
        out = experiment_dir(experiment_id) / f"analysis_{metric}.json"
        out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result


def analyse_all_metrics(
    experiment_id: str,
    *,
    alpha: float = 0.05,
    write: bool = True,
    matched_coverage_threshold: float | None = None,
) -> dict[str, dict[str, Any]]:
    """Run inferential analysis for every supported metric."""
    grouped = load_episode_metric_values(experiment_id, metric="critical_coverage")
    if len(grouped) < 2:
        return {}
    return {
        m: analyse_experiment(
            experiment_id,
            metric=m,
            alpha=alpha,
            write=write,
            matched_coverage_threshold=(
                matched_coverage_threshold
                if matched_coverage_threshold is not None
                else MATCHED_COVERAGE_THRESHOLD
            )
            if m in PRIMARY_INFERENTIAL_METRICS
            else None,
        )
        for m in METRIC_PATHS
    }
