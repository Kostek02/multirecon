"""Thesis body figures — locked claim set + clean display names.

Run: ``python -m mrf.report.thesis_figures``

Naming: see ``results/report/NAMING.md`` (no Path A; encoders Compact/Structured).
Hygiene: no callout boxes, arrows, or on-plot essays.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from mrf.evaluation.plots import STRATEGY_COLORS, STRATEGY_LABELS, _save_figure
from mrf.report.layout import details_campaign_root, report_root

_REPO = Path(__file__).resolve().parents[2]

# Display-only construct labels (H2)
_H2_CONSTRUCTS: list[tuple[str, str]] = [
    ("Budget", "exp05_constructs_budget_pressure"),
    ("False positives", "exp05_constructs_false_positives"),
    ("Sparse", "exp05_constructs_sparse_observation"),
    ("Stopping", "exp05_constructs_stopping_voi"),
    ("IDRF", "exp05_constructs_information_dependency"),
]


def _label(s: str) -> str:
    return STRATEGY_LABELS.get(s, s)


def _color(s: str) -> str:
    return STRATEGY_COLORS.get(s, "#4c72b0")


def _load_seeds(campaign_id: str) -> list[dict[str, Any]]:
    path = details_campaign_root(campaign_id) / "seed_metrics.csv"
    if not path.is_file():
        alt = _REPO / "results" / campaign_id / "seed_metrics.csv"
        path = alt if alt.is_file() else path
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _series(rows: list[dict[str, Any]], metric: str, strategies: list[str]) -> dict[str, list[float]]:
    out: dict[str, list[float]] = {s: [] for s in strategies}
    for r in rows:
        s = r.get("strategy") or ""
        if s not in out:
            continue
        raw = r.get(metric, "")
        if raw is None or raw == "":
            continue
        out[s].append(float(raw))
    return out


def _mean(xs: list[float]) -> float:
    return sum(xs) / len(xs) if xs else float("nan")


def fig_h5_steps_after_critical(out: Path) -> Path:
    """Fig 6.1 — H5 post-critical steps boxplot."""
    import matplotlib.pyplot as plt

    arms = ["dqn", "heuristic", "q_learning", "human"]
    series = _series(_load_seeds("exp05_constructs_stopping_voi"), "steps_after_critical", arms)
    arms = [s for s in arms if series[s]]
    data = [series[s] for s in arms]

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    bp = ax.boxplot(
        data,
        tick_labels=[_label(s) for s in arms],
        patch_artist=True,
        showfliers=True,
        medianprops=dict(color="#333333", linewidth=1.4),
    )
    for patch, s in zip(bp["boxes"], arms):
        patch.set_facecolor(_color(s))
        patch.set_alpha(0.75)
    for i, s in enumerate(arms):
        ax.scatter([i + 1], [_mean(series[s])], color="black", marker="D", s=28, zorder=5)

    ax.set_ylabel("Steps after critical")
    ax.set_title("H5 — Post-critical steps")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    path = out / "fig_h5_steps_after_critical.png"
    _save_figure(fig, path, dpi=200)
    plt.close(fig)
    return path


def fig_h2_steps_across_constructs(out: Path) -> Path:
    """Fig 6.2 — H2 mean steps, dqn vs heuristic, five constructs."""
    import matplotlib.pyplot as plt
    import numpy as np

    labels = [c[0] for c in _H2_CONSTRUCTS]
    dqn_m, heur_m = [], []
    for _, cid in _H2_CONSTRUCTS:
        ser = _series(_load_seeds(cid), "step_count", ["dqn", "heuristic"])
        dqn_m.append(_mean(ser["dqn"]))
        heur_m.append(_mean(ser["heuristic"]))

    x = np.arange(len(labels))
    w = 0.38
    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    ax.bar(x - w / 2, dqn_m, w, label="dqn", color=_color("dqn"), alpha=0.9)
    ax.bar(x + w / 2, heur_m, w, label="heuristic", color=_color("heuristic"), alpha=0.9)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=15, ha="right")
    ax.set_ylabel("Mean step count")
    ax.set_title("H2 — Steps across constructs")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    path = out / "fig_h2_steps_across_constructs.png"
    _save_figure(fig, path, dpi=200)
    plt.close(fig)
    return path


def fig_h4_encoding_side_by_side(out: Path) -> Path:
    """Fig 6.3 — Compact vs structured encoder (obs_v1 | obs_v2)."""
    import matplotlib.pyplot as plt

    arms = ["dqn", "heuristic", "q_learning"]
    panels = [
        ("Compact encoder", "exp04_deep_encoder_iv_obs_v1"),
        ("Structured encoder", "exp04_deep_encoder_iv_obs_v2"),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.6), sharey=True)
    for ax, (panel_title, cid) in zip(axes, panels):
        series = _series(_load_seeds(cid), "critical_coverage", arms)
        data = [series[s] for s in arms]
        parts = ax.violinplot(
            data,
            positions=range(1, len(arms) + 1),
            showmeans=False,
            showmedians=True,
            showextrema=True,
        )
        for body, s in zip(parts["bodies"], arms):
            body.set_facecolor(_color(s))
            body.set_alpha(0.75)
            body.set_edgecolor("black")
        for i, s in enumerate(arms):
            ax.scatter([i + 1], [_mean(series[s])], color="black", zorder=5, s=22, marker="D")
        ax.set_xticks(range(1, len(arms) + 1))
        ax.set_xticklabels([_label(s) for s in arms])
        ax.set_ylim(-0.05, 1.08)
        ax.set_title(panel_title)
        ax.grid(axis="y", alpha=0.25)

    axes[0].set_ylabel("Critical coverage")
    fig.suptitle("H4 — Observation encoding (deep_chain)", fontsize=11)
    fig.tight_layout()
    path = out / "fig_h4_encoding_side_by_side.png"
    _save_figure(fig, path, dpi=200)
    plt.close(fig)
    return path


def fig_h8_sim_vs_live(out: Path) -> Path:
    """Fig 6.4 — Offline simulation vs live Docker: coverage + steps (tiny_office)."""
    import matplotlib.pyplot as plt
    import numpy as np

    arms = ["dqn", "heuristic", "q_learning"]
    off_rows = _load_seeds("exp08_sim_baseline_tiny_office")
    live_rows = _load_seeds("exp08_sim_to_real_tiny_office")
    off_c = _series(off_rows, "critical_coverage", arms)
    live_c = _series(live_rows, "critical_coverage", arms)
    off_s = _series(off_rows, "step_count", arms)
    live_s = _series(live_rows, "step_count", arms)

    off_n = len(off_s[arms[0]])
    live_n = len(live_s[arms[0]])
    x = np.arange(len(arms))
    w = 0.36

    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.7))

    # Panel a — critical coverage (H8 primary)
    ax = axes[0]
    ax.bar(x - w / 2, [_mean(off_c[s]) for s in arms], w, label=f"Offline sim n={off_n}", color="#4c78a8", alpha=0.9)
    ax.bar(x + w / 2, [_mean(live_c[s]) for s in arms], w, label=f"Live Docker n={live_n}", color="#f58518", alpha=0.9)
    ax.set_xticks(x)
    ax.set_xticklabels([_label(s) for s in arms])
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Critical coverage")
    ax.set_title("Coverage")
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    ax.grid(axis="y", alpha=0.25)

    # Panel b — steps (behaviour)
    ax = axes[1]
    off_m = [_mean(off_s[s]) for s in arms]
    live_m = [_mean(live_s[s]) for s in arms]
    ax.bar(x - w / 2, off_m, w, color="#4c78a8", alpha=0.9)
    ax.bar(x + w / 2, live_m, w, color="#f58518", alpha=0.9)
    ax.set_xticks(x)
    ax.set_xticklabels([_label(s) for s in arms])
    ax.set_ylabel("Mean step count")
    ax.set_title("Cost")
    ymax = max(off_m + live_m) * 1.12
    ax.set_ylim(0, ymax)
    for i in range(len(arms)):
        ax.text(x[i] - w / 2, off_m[i] + ymax * 0.015, f"{off_m[i]:.1f}", ha="center", va="bottom", fontsize=7)
        ax.text(x[i] + w / 2, live_m[i] + ymax * 0.015, f"{live_m[i]:.1f}", ha="center", va="bottom", fontsize=7)
    ax.grid(axis="y", alpha=0.25)

    fig.suptitle("H8 — Offline simulation vs live Docker (tiny_office)", fontsize=11)
    fig.tight_layout()
    path = out / "fig_h8_sim_vs_live_tiny.png"
    _save_figure(fig, path, dpi=200)
    plt.close(fig)
    return path


def fig_optimisation_coverage_vs_steps(out: Path) -> Path:
    """Fig 6.5 — Mean critical coverage vs mean steps (stopping_voi)."""
    import matplotlib.pyplot as plt

    arms = ["no_recon", "dqn", "heuristic", "q_learning", "human"]
    rows = _load_seeds("exp05_constructs_stopping_voi")
    crit = _series(rows, "critical_coverage", arms)
    steps = _series(rows, "step_count", arms)

    fig, ax = plt.subplots(figsize=(6.2, 4.0))
    for s in arms:
        if not crit[s] or not steps[s]:
            continue
        ax.scatter(
            [_mean(steps[s])],
            [_mean(crit[s])],
            s=90,
            color=_color(s),
            zorder=3,
            edgecolors="black",
            linewidths=0.6,
            label=_label(s),
        )
        ax.annotate(
            _label(s),
            (_mean(steps[s]), _mean(crit[s])),
            textcoords="offset points",
            xytext=(6, 4),
            fontsize=8,
        )

    ax.set_xlabel("Mean step count")
    ax.set_ylabel("Mean critical coverage")
    ax.set_ylim(-0.05, 1.08)
    ax.set_title("Optimisation — Coverage vs cost (stopping scenario)")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    path = out / "fig_optimisation_coverage_vs_steps.png"
    _save_figure(fig, path, dpi=200)
    plt.close(fig)
    return path


def write_captions(out: Path, paths: dict[str, Path]) -> Path:
    text = f"""# Thesis figure captions (Word-ready)

Figures: `results/report/figures/thesis/`. Naming: [`NAMING.md`](../NAMING.md).  
Diamond = mean. Box centre line = median. **oracle** = scripted path (machine id `human`), n=1.  
**Episode** = one seeded run of one strategy.

## Fig 6.1 — H5 post-critical steps
**File:** `{paths['h5'].name}`  
**Caption.** Per-episode steps after the first critical host is found on the stopping scenario (`stopping_voi`). Boxes show the interquartile range; diamonds mark means. DQN mean 2.71 (n=100) versus heuristic 6.72 (n=100) versus Q-learning 5.45 (n=94) versus oracle 1 (n=1). Heuristic doctrine continues the scan catalogue after critical knowledge; DQN shortens that tail.

## Fig 6.2 — H2 steps across constructs
**File:** `{paths['h2'].name}`  
**Caption.** Mean episode step count for dqn versus heuristic on the five evaluation-freeze constructs (budget, false positives, sparse, stopping, IDRF). Lower is cheaper. Means over offline episodes (n=100 per arm). Inferential Cliff’s δ and BH-adjusted tests for gated step count are in Table T6.2 / `STATS.md`.

## Fig 6.3 — H4 observation encoding
**File:** `{paths['h4'].name}`  
**Caption.** Per-episode critical coverage on `deep_chain` under two observation encoders (n=100 episodes per cell). **Compact encoder** (`obs_v1`): catalogue flags plus global counts. **Structured encoder** (`obs_v2`): per-host services, critical flags, reachability, pivots, budget features. Violins show seed distributions; diamonds mark means. Encoding flips learner success (DQN 0.00 to 0.71; Q-learning 0.53 to 0.00); heuristic stays near 0.94 on both.

## Fig 6.4 — H8 offline simulation vs live Docker
**File:** `{paths['h8'].name}`  
**Caption.** Same topology (`tiny_office`): offline simulation (n=100) versus live Docker compose with Nmap fixtures (n=30). Left: mean critical coverage (H8 primary; tolerance Δ ≤ 0.15). Right: mean step count (behaviour). Coverage stays near 1.0; Q-learning live cost rises from 7.1 to 46.0 steps. `small_office` parity is table-only (`h8_parity.md`). Cross-topology transfer is out of scope.

## Fig 6.5 — Optimisation snapshot
**File:** `{paths['opt'].name}`  
**Caption.** Mean critical coverage versus mean step count on the stopping scenario (one point per arm). Desirable region is high coverage and low cost. DQN sits nearer that region than heuristic; oracle is the descriptive ceiling; no_recon has zero coverage.

## Glossary
- **Critical coverage** — fraction of mission-critical hosts discovered in an episode.  
- **Step count** — recon actions until stop or budget.  
- **Evaluation freeze** — locked campaign set under the preregistered protocol file `confirmatory_v3_0_0.yaml`.  
- Prefer “offline simulation vs live Docker (same topology)” over informal transfer shorthand.
"""
    path = out / "CAPTIONS.md"
    path.write_text(text, encoding="utf-8")
    (report_root() / "FIGURE_CAPTIONS.md").write_text(text, encoding="utf-8")
    return path


def build_all(*, repo: Path | None = None) -> dict[str, Path]:
    import shutil

    out = report_root(repo) / "figures" / "thesis"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    paths = {
        "h5": fig_h5_steps_after_critical(out),
        "h2": fig_h2_steps_across_constructs(out),
        "h4": fig_h4_encoding_side_by_side(out),
        "h8": fig_h8_sim_vs_live(out),
        "opt": fig_optimisation_coverage_vs_steps(out),
    }
    write_captions(out, paths)
    print("thesis figures →", out)
    for k, p in paths.items():
        print(f"  {k}: {p.name}")
    return paths


def main() -> None:
    build_all()


if __name__ == "__main__":
    main()
