"""Bundle selected figures with a small manifest and captions."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

from mrf.analysis.stats import METRIC_PATHS, _cliffs_delta, _metric_value
from mrf.evaluation.plots import (
    DEFAULT_FIGURE_DPI,
    STRATEGY_COLORS,
    _load_episode_metrics,
    _require_matplotlib,
    generate_figures,
    plot_behaviour_space_scatter,
    plot_reward_decomposition,
)
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]

TIER_A = ("dashboard", "coverage_curves", "knowledge_growth", "critical_discovery_timeline", "effect_size_forest")
TIER_B = (
    "strategy_decision_overlay",
    "redundancy_curves",
    "heuristic_rule_timelines",
    "q_margin_curves",
    "oracle_vs_qlearning",
    "reward_decomposition",
    "behaviour_space_scatter",
)
TIER_C = ("radar_chart", "strategy_pairing_heatmap")
TIER_D = ("topology_diagram",)
TIER_E = ("action_histogram", "timelines")

_CAPTIONS = {
    "dashboard": "Strategy comparison dashboard across primary outcome metrics.",
    "coverage_curves": "Coverage accumulation over episode steps by strategy.",
    "knowledge_growth": "Cumulative facts gained per step.",
    "critical_discovery_timeline": "Step at which critical asset was first discovered.",
    "effect_size_forest": "Pairwise Cliff's δ effect sizes (descriptive; n≥5 for inferential claims).",
    "strategy_decision_overlay": "Action timeline overlay across strategies.",
    "redundancy_curves": "Redundant scan accumulation over steps.",
    "heuristic_rule_timelines": "Heuristic rule activation by step.",
    "q_margin_curves": "Q-value margin at decision steps (Q-learning).",
    "oracle_vs_qlearning": "Oracle vs Q-learning action alignment.",
    "reward_decomposition": "Per-step reward component decomposition.",
    "behaviour_space_scatter": "Episode length vs policy divergence by strategy.",
    "radar_chart": "Normalised multi-metric strategy profile (0–1, higher is better per axis).",
    "strategy_pairing_heatmap": "Cliff's δ matrix between strategy pairs.",
    "topology_diagram": "Attack-path topology (oracle-derived).",
    "action_histogram": "Distribution of action types per strategy.",
    "timelines": "Per-episode step timelines.",
}


def _normalise_metric(values: dict[str, float], *, higher_better: bool = True) -> dict[str, float]:
    if not values:
        return {}
    lo, hi = min(values.values()), max(values.values())
    if hi == lo:
        return {k: 0.5 for k in values}
    out = {}
    for k, v in values.items():
        x = (v - lo) / (hi - lo)
        out[k] = x if higher_better else 1.0 - x
    return out


def plot_radar_chart(
    experiment_id: str,
    *,
    output_dir: Path | str,
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    plt = _require_matplotlib()
    import numpy as np

    metrics = _load_episode_metrics(experiment_id)
    if not metrics:
        return None
    radar_metrics = (
        "critical_coverage",
        "facts_per_action",
        "step_count",
        "policy_divergence_rate",
        "budget_utilisation",
    )
    strategies = sorted({m.get("strategy") or "unknown" for m in metrics})
    raw_means: dict[str, dict[str, list[float]]] = {
        s: {metric: [] for metric in radar_metrics} for s in strategies
    }
    for row in metrics:
        s = row.get("strategy") or "unknown"
        for metric in radar_metrics:
            if metric in METRIC_PATHS:
                val = _metric_value(row, metric)
            elif metric == "policy_divergence_rate":
                val = float(row.get("behaviour", {}).get("policy_divergence_rate", 0))
            elif metric == "budget_utilisation":
                val = float(row.get("efficiency", {}).get("budget_utilisation", 0))
            else:
                val = 0.0
            raw_means[s][metric].append(val)
    means: dict[str, dict[str, float]] = {}
    for s in strategies:
        means[s] = {
            metric: (sum(vals) / len(vals) if vals else 0.0)
            for metric, vals in raw_means[s].items()
        }

    labels = list(radar_metrics)
    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    for strategy in strategies:
        higher_better = {m: m != "step_count" and m != "policy_divergence_rate" for m in radar_metrics}
        normed = []
        for metric in radar_metrics:
            col = {s: means[s][metric] for s in strategies}
            n = _normalise_metric(col, higher_better=higher_better[metric])
            normed.append(n.get(strategy, 0.5))
        normed += normed[:1]
        ax.plot(angles, normed, label=strategy, color=STRATEGY_COLORS.get(strategy, "#333"))
        ax.fill(angles, normed, alpha=0.1, color=STRATEGY_COLORS.get(strategy, "#333"))
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, size=8)
    ax.set_ylim(0, 1)
    ax.set_title("Strategy radar (normalised)")
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1), fontsize=8)
    out = Path(output_dir) / "radar_chart.png"
    fig.tight_layout()
    fig.savefig(out, dpi=dpi)
    plt.close(fig)
    return out


def plot_strategy_pairing_heatmap(
    experiment_id: str,
    *,
    output_dir: Path | str,
    dpi: int = DEFAULT_FIGURE_DPI,
    min_n: int = 5,
) -> Path | None:
    plt = _require_matplotlib()
    import numpy as np

    metrics = _load_episode_metrics(experiment_id)
    if not metrics:
        return None
    strategies = sorted({m.get("strategy") or "unknown" for m in metrics})
    counts = {s: sum(1 for m in metrics if (m.get("strategy") or "unknown") == s) for s in strategies}
    if max(counts.values(), default=0) < min_n:
        return None

    metric = "critical_coverage"
    grouped: dict[str, list[float]] = {s: [] for s in strategies}
    for row in metrics:
        grouped[row.get("strategy") or "unknown"].append(_metric_value(row, metric))

    n = len(strategies)
    matrix = np.zeros((n, n))
    for i, sa in enumerate(strategies):
        for j, sb in enumerate(strategies):
            if i == j:
                matrix[i, j] = 0.0
            else:
                matrix[i, j] = _cliffs_delta(grouped[sa], grouped[sb])

    fig, ax = plt.subplots(figsize=(6, 5))
    im = ax.imshow(matrix, cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels(strategies, rotation=45, ha="right")
    ax.set_yticklabels(strategies)
    ax.set_title(f"Cliff's δ — {metric}")
    fig.colorbar(im, ax=ax, fraction=0.046)
    out = Path(output_dir) / "strategy_pairing_heatmap.png"
    fig.tight_layout()
    fig.savefig(out, dpi=dpi)
    plt.close(fig)
    return out


def _write_topology_diagram(scenario_id: str, output_dir: Path) -> Path | None:
    from mrf.report.topology_diagram import write_topology_diagram_by_id

    try:
        out = output_dir / "topology_diagram.md"
        write_topology_diagram_by_id(scenario_id, out)
        return out
    except FileNotFoundError:
        return None


def _copy_as_pdf(png_path: Path) -> Path | None:
    if not png_path.is_file():
        return None
    pdf_path = png_path.with_suffix(".pdf")
    try:
        from PIL import Image

        img = Image.open(png_path)
        if img.mode == "RGBA":
            img = img.convert("RGB")
        img.save(pdf_path, "PDF", resolution=300.0)
        return pdf_path
    except ImportError:
        shutil.copy2(png_path, pdf_path)
        return pdf_path


def build_figure_pack(
    experiment_id: str,
    *,
    campaign_id: str | None = None,
    scenario_id: str | None = None,
    output_dir: Path | str | None = None,
    tiers: tuple[str, ...] = ("A", "B", "C", "D"),
    checkpoint_path: Path | str | None = None,
    min_n_for_inferential: int = 5,
) -> dict[str, Any]:
    """Generate Figure Pack with manifest and FIGURES.md."""
    pack_root = Path(output_dir) if output_dir else _REPO_ROOT / "results" / (campaign_id or experiment_id) / "chapter_figures"
    fig_dir = pack_root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    base_paths = generate_figures(
        experiment_id,
        output_dir=fig_dir,
        checkpoint_path=checkpoint_path,
        publication=True,
    )

    extra: dict[str, Any] = {}
    tier_set = {t.upper() for t in tiers}
    if "C" in tier_set:
        extra["radar_chart"] = plot_radar_chart(experiment_id, output_dir=fig_dir)
        extra["strategy_pairing_heatmap"] = plot_strategy_pairing_heatmap(
            experiment_id, output_dir=fig_dir, min_n=min_n_for_inferential
        )
    if "D" in tier_set and scenario_id:
        extra["topology_diagram"] = _write_topology_diagram(scenario_id, fig_dir)
    if "B" in tier_set:
        extra["behaviour_space_scatter"] = plot_behaviour_space_scatter(
            experiment_id, output_dir=fig_dir
        )
        eps_root = experiment_dir(experiment_id) / "episodes"
        if eps_root.is_dir():
            first_ep = next((p for p in sorted(eps_root.iterdir()) if p.is_dir()), None)
            if first_ep:
                extra["reward_decomposition"] = plot_reward_decomposition(
                    first_ep, output_path=fig_dir / "reward_decomposition.png"
                )

    all_keys = set(base_paths) | set(extra)
    manifest_entries: list[dict[str, Any]] = []

    def _register(key: str, path: Path | None, tier: str) -> None:
        if path is None or not Path(path).is_file():
            return
        p = Path(path)
        pdf = _copy_as_pdf(p) if p.suffix == ".png" else None
        entry: dict[str, Any] = {
            "key": key,
            "tier": tier,
            "path_png": str(p.relative_to(pack_root)) if p.suffix == ".png" else None,
            "path_pdf": str(pdf.relative_to(pack_root)) if pdf else None,
            "path_md": str(p.relative_to(pack_root)) if p.suffix == ".md" else None,
            "caption": _CAPTIONS.get(key, key.replace("_", " ").title()),
        }
        manifest_entries.append(entry)

    tier_map: dict[str, str] = {}
    for k in TIER_A:
        tier_map[k] = "A"
    for k in TIER_B:
        tier_map[k] = "B"
    for k in TIER_C:
        tier_map[k] = "C"
    for k in TIER_D:
        tier_map[k] = "D"
    for k in TIER_E:
        tier_map[k] = "E"

    for key in sorted(all_keys):
        tier = tier_map.get(key, "E")
        if tier not in tier_set and tier != "A":
            continue
        val = extra.get(key) or base_paths.get(key)
        if isinstance(val, list):
            for i, p in enumerate(val):
                if p:
                    _register(f"{key}_{i}", Path(p), tier)
        elif isinstance(val, dict):
            for name, p in val.items():
                if p:
                    _register(f"{key}_{name}", Path(p), tier)
        elif val:
            _register(key, Path(val), tier)

    manifest = {
        "experiment_id": experiment_id,
        "campaign_id": campaign_id,
        "tiers": list(tier_set),
        "figures": manifest_entries,
    }
    (pack_root / "figure_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    lines = [
        f"# Figure Pack — {campaign_id or experiment_id}",
        "",
        "LaTeX-ready figure list. All PNGs at 300 dpi unless noted.",
        "",
        "| Figure | Tier | Caption | PNG | PDF | Mermaid |",
        "| ------ | ---- | ------- | --- | --- | ------- |",
    ]
    for i, entry in enumerate(manifest_entries, 1):
        lines.append(
            f"| Fig {i} | {entry['tier']} | {entry['caption']} | "
            f"`{entry.get('path_png') or '—'}` | `{entry.get('path_pdf') or '—'}` | "
            f"`{entry.get('path_md') or '—'}` |"
        )
    (pack_root / "FIGURES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return manifest
