"""Plot helpers for experiment logs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.analysis.stats import METRIC_PATHS
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]

# Shared strategy colours across plots
STRATEGY_COLORS = {
    "no_recon": "#9e9e9e",
    "heuristic": "#1f77b4",
    "human": "#2ca02c",  # internal id; display as oracle
    "oracle": "#2ca02c",
    "q_learning": "#ff7f0e",
    "dqn": "#d62728",
}

# Report / axis labels — machine ids stay heuristic|human|…; plots show these.
STRATEGY_LABELS = {
    "no_recon": "no_recon",
    "heuristic": "heuristic",
    "human": "oracle",  # n=1 scripted BFS/oracle path — not a human study
    "oracle": "oracle",
    "q_learning": "q_learning",
    "dqn": "dqn",
}


def strategy_label(name: str) -> str:
    return STRATEGY_LABELS.get(name, name)


def strategy_labels(names: list[str] | tuple[str, ...]) -> list[str]:
    return [strategy_label(n) for n in names]

DEFAULT_FIGURE_DPI = 300
SCREEN_FIGURE_DPI = 150


def _save_figure(fig, path: Path, *, dpi: int = SCREEN_FIGURE_DPI, **kwargs) -> None:
    """Write PNG via memory buffer — avoids ETIMEDOUT on synced volumes."""
    from io import BytesIO

    from mrf.util.retry_io import write_bytes

    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, **kwargs)
    write_bytes(Path(path), buf.getvalue())


def apply_publication_style() -> None:
    """Shared matplotlib style for exported figures."""
    plt = _require_matplotlib()
    plt.rcParams.update(
        {
            "figure.dpi": DEFAULT_FIGURE_DPI,
            "savefig.dpi": DEFAULT_FIGURE_DPI,
            "font.size": 10,
            "axes.titlesize": 11,
            "axes.labelsize": 10,
            "legend.fontsize": 9,
            "figure.figsize": (8, 5),
        }
    )

_METRIC_LABELS = {
    "critical_coverage": "Critical coverage",
    "host_coverage": "Host coverage",
    "service_coverage": "Service coverage",
    "facts_per_action": "Facts per action",
    "step_count": "Step count",
    "steps_after_critical": "Steps after critical",
    "exploitation_success": "Exploitation success",
    "redundancy_rate": "Redundancy rate",
}

_DASHBOARD_METRICS = (
    ("critical_coverage", "coverage", "critical_mean"),
    ("step_count", "cost", "step_count_mean"),
    ("facts_per_action", "efficiency", "facts_per_action_mean"),
    ("steps_after_critical", "stopping", "steps_after_critical_mean"),
    ("exploitation_success", "downstream_utility", "success_rate"),
    ("redundancy_rate", "redundancy", "redundancy_rate_mean"),
)


def _require_matplotlib():
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:  # pragma: no cover
        raise ImportError(
            "matplotlib is required for plot generation; install with: pip install matplotlib"
        ) from exc
    return plt


def _load_episode_metrics(experiment_id: str) -> list[dict[str, Any]]:
    root = experiment_dir(experiment_id) / "episodes"
    metrics: list[dict[str, Any]] = []
    for episode_path in sorted(p for p in root.iterdir() if p.is_dir()):
        path = episode_path / "metrics.json"
        if path.is_file():
            metrics.append(json.loads(path.read_text(encoding="utf-8")))
    return metrics


def _metric_series(metrics: list[dict[str, Any]], metric: str) -> dict[str, list[float]]:
    from mrf.analysis.stats import _metric_value

    grouped: dict[str, list[float]] = {}
    for row in metrics:
        strategy = row.get("strategy") or "unknown"
        grouped.setdefault(strategy, []).append(_metric_value(row, metric))
    return grouped


def plot_strategy_boxplots(
    experiment_id: str,
    *,
    metrics: tuple[str, ...] | None = None,
    output_dir: Path | str | None = None,
    dpi: int = SCREEN_FIGURE_DPI,
) -> list[Path]:
    """Write boxplot PNGs per metric under results/{experiment_id}/figures/."""
    plt = _require_matplotlib()
    chosen = metrics or tuple(METRIC_PATHS.keys())
    episode_metrics = _load_episode_metrics(experiment_id)
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)

    paths: list[Path] = []
    for metric in chosen:
        grouped = _metric_series(episode_metrics, metric)
        strategies = sorted(grouped)
        counts = [len(grouped[s]) for s in strategies]
        if max(counts, default=0) < 2:
            continue
        data = [grouped[s] for s in strategies]
        fig, ax = plt.subplots(figsize=(8, 4))
        bp = ax.boxplot(data, tick_labels=strategy_labels(strategies), patch_artist=True)
        for patch, strategy in zip(bp["boxes"], strategies):
            patch.set_facecolor(STRATEGY_COLORS.get(strategy, "#4c72b0"))
        ax.set_title(_METRIC_LABELS.get(metric, metric))
        ax.set_ylabel(metric)
        ax.grid(axis="y", alpha=0.3)
        if max(counts) < 5:
            ax.text(
                0.02,
                0.98,
                "Descriptive only (n<5 per group)",
                transform=ax.transAxes,
                fontsize=8,
                va="top",
                style="italic",
            )
        path = out / f"boxplot_{metric}.png"
        fig.tight_layout()
        _save_figure(fig, path, dpi=dpi)
        plt.close(fig)
        paths.append(path)
    return paths


def plot_learning_curve(
    checkpoint_path: Path | str,
    *,
    output_path: Path | str | None = None,
) -> Path | None:
    """Summary figure from a trained Q-learning checkpoint."""
    plt = _require_matplotlib()
    path = Path(checkpoint_path)
    if not path.is_file():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    episodes = int(payload.get("training_episodes", 0))
    q_table = payload.get("q_table", {})
    if episodes <= 0 or not q_table:
        return None

    unique_states = len(q_table)
    entry_count = sum(len(actions) for actions in q_table.values())

    out = (
        Path(output_path)
        if output_path
        else _REPO_ROOT / "results" / "training" / f"{path.stem}_summary.png"
    )
    out.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["unique_states", "q_entries"], [unique_states, entry_count])
    ax.set_title(f"Q-table summary ({episodes} training episodes)")
    ax.set_ylabel("count")
    fig.tight_layout()
    _save_figure(fig, out, dpi=150)
    plt.close(fig)
    return out


def plot_reward_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    """Cumulative reward by step for each episode."""
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    plotted = False
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        cumulative = 0.0
        xs, ys = [], []
        for event in _load_step_events(ep):
            reward = event.get("payload", {}).get("reward", {})
            total = reward.get("total", 0) if isinstance(reward, dict) else float(reward or 0)
            cumulative += float(total)
            xs.append(int(event.get("step", 0)))
            ys.append(cumulative)
        if xs:
            label = f"{manifest.get('strategy')}_s{manifest.get('seed')}"
            ax.plot(xs, ys, marker="o", label=label)
            plotted = True
    if not plotted:
        plt.close(fig)
        return None
    ax.set_title("Cumulative reward")
    ax.set_xlabel("step")
    ax.set_ylabel("cumulative reward")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    path = out / "reward_curve.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def _episode_metric_bar(
    experiment_id: str,
    strategies: tuple[str, str],
    metric: str,
    *,
    output_dir: Path | str | None,
    filename: str,
) -> Path | None:
    plt = _require_matplotlib()
    from mrf.analysis.stats import _metric_value

    episode_metrics = _load_episode_metrics(experiment_id)
    values: dict[str, float] = {}
    for row in episode_metrics:
        strat = row.get("strategy")
        if strat in strategies and strat not in values:
            values[strat] = float(_metric_value(row, metric))
    if not all(s in values for s in strategies):
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar(list(strategies), [values[s] for s in strategies], color=["C0", "C1"])
    ax.set_title(f"{metric}: {' vs '.join(strategies)}")
    ax.set_ylabel(metric)
    path = out / filename
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_oracle_vs_qlearning(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    return _episode_metric_bar(
        experiment_id,
        ("human", "q_learning"),
        "step_count",
        output_dir=output_dir,
        filename="oracle_vs_qlearning.png",
    )


def plot_heuristic_vs_human(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    return _episode_metric_bar(
        experiment_id,
        ("heuristic", "human"),
        "step_count",
        output_dir=output_dir,
        filename="heuristic_vs_human.png",
    )


def plot_campaign_dashboard(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    """2×3 strategy comparison panel from experiment summary.json."""
    plt = _require_matplotlib()
    summary_path = experiment_dir(experiment_id) / "summary.json"
    if not summary_path.is_file():
        return None
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    strategies_data = summary.get("strategies", {})
    if not strategies_data:
        return None

    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(2, 3, figsize=(12, 7))
    axes_flat = axes.flatten()
    strategy_names = sorted(strategies_data.keys())

    for ax, (metric_key, block, field) in zip(axes_flat, _DASHBOARD_METRICS):
        values = [strategies_data[s].get(block, {}).get(field, 0.0) for s in strategy_names]
        bars = ax.bar(strategy_labels(strategy_names), values, color="steelblue", alpha=0.85)
        ax.set_title(_METRIC_LABELS.get(metric_key, metric_key))
        ax.tick_params(axis="x", rotation=25)
        ax.grid(axis="y", alpha=0.3)
        for bar, val in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f"{val:.2f}", ha="center", va="bottom", fontsize=8)

    fig.suptitle(f"Campaign dashboard — {experiment_id}", fontsize=12)
    fig.tight_layout()
    path = out / "dashboard.png"
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_effect_size_forest(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    """Forest plot of Cliff's delta from inferential analysis artefacts."""
    plt = _require_matplotlib()
    from mrf.analysis.stats import METRIC_PATHS

    exp_root = experiment_dir(experiment_id)
    pairs: list[tuple[str, str, str, float]] = []
    for metric in METRIC_PATHS:
        analysis_path = exp_root / f"analysis_{metric}.json"
        if not analysis_path.is_file():
            continue
        data = json.loads(analysis_path.read_text(encoding="utf-8"))
        for result in data.get("pairwise_mann_whitney") or []:
            if not isinstance(result, dict):
                continue
            delta = result.get("cliffs_delta")
            if delta is None:
                continue
            left = result.get("left", "?")
            right = result.get("right", "?")
            pair_key = f"{left} vs {right}"
            pairs.append((metric, pair_key, result.get("significant", False), float(delta)))

    if not pairs:
        return None

    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)

    labels = [f"{m}: {p}" for m, p, _, _ in pairs]
    deltas = [d for _, _, _, d in pairs]
    colors = ["C2" if sig else "C0" for _, _, sig, _ in pairs]

    fig, ax = plt.subplots(figsize=(10, max(4, len(pairs) * 0.35)))
    y_pos = range(len(pairs))
    ax.barh(list(y_pos), deltas, color=colors, alpha=0.8)
    ax.set_yticks(list(y_pos))
    ax.set_yticklabels(labels, fontsize=8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.axvline(0.147, color="gray", linestyle="--", linewidth=0.6, label="small effect")
    ax.axvline(-0.147, color="gray", linestyle="--", linewidth=0.6)
    ax.set_xlabel("Cliff's δ")
    ax.set_title(f"Effect sizes — {experiment_id}")
    ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    path = out / "effect_size_forest.png"
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def generate_figures(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
    checkpoint_path: Path | str | None = None,
    publication: bool = False,
) -> dict[str, Any]:
    """Generate all standard figures for an experiment."""
    if publication:
        apply_publication_style()
    dpi = DEFAULT_FIGURE_DPI if publication else SCREEN_FIGURE_DPI
    boxplots = plot_strategy_boxplots(experiment_id, output_dir=output_dir, dpi=dpi)
    coverage = plot_coverage_curves(experiment_id, output_dir=output_dir)
    timelines = plot_episode_timelines(experiment_id, output_dir=output_dir)
    redundancy = plot_redundancy_curves(experiment_id, output_dir=output_dir)
    learning = None
    if checkpoint_path is not None:
        learning = plot_training_convergence(
            checkpoint_path,
            output_path=(
                Path(output_dir) / "training_convergence.png"
                if output_dir
                else _REPO_ROOT / "results" / experiment_id / "figures" / "training_convergence.png"
            ),
        )
    return {
        "dashboard": plot_campaign_dashboard(experiment_id, output_dir=output_dir),
        "effect_size_forest": plot_effect_size_forest(experiment_id, output_dir=output_dir),
        "boxplots": boxplots,
        "coverage_curves": coverage,
        "strategy_overlay": plot_strategy_overlay_coverage(experiment_id, output_dir=output_dir),
        "knowledge_growth": plot_knowledge_growth_curves(experiment_id, output_dir=output_dir),
        "timelines": timelines,
        "redundancy_curves": redundancy,
        "training_convergence": learning,
        "critical_discovery_timeline": plot_critical_discovery_timeline(experiment_id, output_dir=output_dir),
        "action_histogram": plot_action_histogram(experiment_id, output_dir=output_dir),
        "strategy_decision_overlay": plot_strategy_decision_overlay(experiment_id, output_dir=output_dir),
        "heuristic_rule_timelines": plot_heuristic_rule_timelines(experiment_id, output_dir=output_dir),
        "q_margin_curves": plot_q_margin_curves(experiment_id, output_dir=output_dir),
        "reward_curve": plot_reward_curves(experiment_id, output_dir=output_dir),
        "policy_comparison": plot_policy_comparison(
            experiment_id,
            output_dir=output_dir or experiment_dir(experiment_id) / "figures",
            dpi=dpi,
        ),
        "oracle_vs_qlearning": plot_oracle_vs_qlearning(experiment_id, output_dir=output_dir),
        "heuristic_vs_human": plot_heuristic_vs_human(experiment_id, output_dir=output_dir),
        "information_gain_curves": plot_information_gain_curves(experiment_id, output_dir=output_dir),
        "belief_entropy_curves": plot_belief_entropy_curves(experiment_id, output_dir=output_dir),
        "violins": plot_strategy_violins(experiment_id, output_dir=output_dir, dpi=dpi),
        "regret_curves": plot_regret_curves(experiment_id, output_dir=output_dir),
        "behaviour_mds": plot_behaviour_mds(experiment_id, output_dir=output_dir),
    }


def write_visual_summary(
    experiment_id: str,
    figure_paths: dict[str, Any],
    *,
    output_dir: Path | str | None = None,
) -> Path:
    """Markdown index of generated figures for campaign reports."""
    out_dir = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    labels = {
        "boxplots": "Strategy metric boxplots",
        "coverage_curves": "Coverage over steps",
        "strategy_overlay": "Strategy overlay coverage",
        "knowledge_growth": "Knowledge growth curves",
        "timelines": "Per-episode timelines",
        "redundancy_curves": "Redundant scan accumulation",
        "training_convergence": "RL training convergence",
        "critical_discovery_timeline": "Critical discovery timing",
        "action_histogram": "Action type histogram",
        "strategy_decision_overlay": "Strategy decision overlay",
        "heuristic_rule_timelines": "Heuristic rule activation",
        "q_margin_curves": "Q-value margin curves",
        "dashboard": "Campaign strategy dashboard (2×3)",
        "effect_size_forest": "Pairwise effect sizes (Cliff's δ)",
    }
    lines = [
        f"# Visual summary — {experiment_id}",
        "",
        "Figures generated from frozen episode logs. Open PNGs in this directory.",
        "",
    ]
    for key, label in labels.items():
        val = figure_paths.get(key)
        if val is None:
            continue
        if isinstance(val, dict):
            for name, path in sorted(val.items()):
                if path is not None:
                    rel = Path(path).name
                    lines.append(f"- [{label}: {name}]({rel})")
        elif isinstance(val, Path):
            lines.append(f"- [{label}]({val.name})")
    reports = out_dir.parent / "reports"
    if (reports / "oracle_brief.md").is_file():
        lines.extend(["", "## Reports", "", "- [Oracle brief](../reports/oracle_brief.md)", ""])
    if (reports / "strategy_diff.md").is_file():
        lines.append("- [Strategy diff](../reports/strategy_diff.md)")
    path = out_dir / "visual_summary.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _episode_step_series(episode_dir: Path) -> list[dict[str, Any]]:
    from mrf.logging.schema import EVENT_STEP_COMPLETED

    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]
    rows: list[dict[str, Any]] = []
    redundant = 0
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = event.get("payload", {})
        if payload.get("redundant"):
            redundant += 1
        rows.append(
            {
                "step": event.get("step"),
                "critical": payload.get("coverage", {}).get("critical", 0),
                "service": payload.get("coverage", {}).get("service", 0),
                "host": payload.get("coverage", {}).get("host", 0),
                "budget": payload.get("budget_remaining"),
                "redundant_cumulative": redundant,
            }
        )
    return rows


def plot_coverage_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    metrics = ("critical", "service", "host")
    titles = ("Critical coverage", "Service coverage", "Host coverage")
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        label = f"{manifest.get('strategy')}_s{manifest.get('seed')}"
        series = _episode_step_series(ep)
        if not series:
            continue
        steps = [r["step"] for r in series]
        for ax, metric, title in zip(axes, metrics, titles):
            ax.plot(steps, [r[metric] for r in series], marker="o", label=label)
            ax.set_title(title)
            ax.set_xlabel("step")
            ax.grid(alpha=0.3)
    for ax in axes:
        ax.legend(fontsize=7)
    path = out / "coverage_curves.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_redundancy_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        label = f"{manifest.get('strategy')}_s{manifest.get('seed')}"
        series = _episode_step_series(ep)
        if not series:
            continue
        ax.plot(
            [r["step"] for r in series],
            [r["redundant_cumulative"] for r in series],
            marker="o",
            label=label,
        )
    ax.set_title("Redundant action accumulation")
    ax.set_xlabel("step")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    path = out / "redundancy_curves.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_episode_timelines(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> list[Path]:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        series = _episode_step_series(ep)
        if not series:
            continue
        fig, ax1 = plt.subplots(figsize=(8, 3))
        steps = [r["step"] for r in series]
        ax1.plot(steps, [r["critical"] for r in series], label="critical", color="C0")
        ax1.set_ylabel("critical coverage")
        ax2 = ax1.twinx()
        ax2.plot(steps, [r["budget"] for r in series], label="budget", color="C1", linestyle="--")
        ax2.set_ylabel("budget remaining")
        ax1.set_xlabel("step")
        ax1.set_title(f"{manifest.get('episode_id')}")
        ax1.grid(alpha=0.3)
        path = out / f"timeline_{manifest.get('strategy')}_s{manifest.get('seed')}.png"
        fig.tight_layout()
        _save_figure(fig, path, dpi=150)
        plt.close(fig)
        paths.append(path)
    return paths


def plot_strategy_overlay_coverage(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        label = f"{manifest.get('strategy')}_s{manifest.get('seed')}"
        series = _episode_step_series(ep)
        if not series:
            continue
        ax.plot(
            [r["step"] for r in series],
            [r["critical"] for r in series],
            marker="o",
            label=label,
        )
    ax.set_title("Critical coverage by strategy (overlay)")
    ax.set_xlabel("step")
    ax.set_ylabel("critical coverage")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    path = out / "strategy_overlay_coverage.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_knowledge_growth_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    plt = _require_matplotlib()
    from mrf.logging.schema import EVENT_STEP_COMPLETED

    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        label = f"{manifest.get('strategy')}_s{manifest.get('seed')}"
        events = [
            json.loads(line)
            for line in (ep / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        ]
        steps: list[int] = []
        facts: list[int] = []
        for event in events:
            if event.get("event_type") != EVENT_STEP_COMPLETED:
                continue
            payload = event.get("payload", {})
            cum = payload.get("cumulative", {})
            steps.append(int(event.get("step", 0)))
            facts.append(int(cum.get("facts_discovered", 0)))
        if steps:
            ax.plot(steps, facts, marker="o", label=label)
    ax.set_title("Cumulative facts discovered")
    ax.set_xlabel("step")
    ax.set_ylabel("facts")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    path = out / "knowledge_growth_curves.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_information_gain_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    """Per-step marginal information gain (facts_gained) by episode."""
    plt = _require_matplotlib()
    from mrf.logging.schema import EVENT_STEP_COMPLETED

    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        label = f"{manifest.get('strategy')}_s{manifest.get('seed')}"
        events = [
            json.loads(line)
            for line in (ep / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        ]
        steps: list[int] = []
        gains: list[int] = []
        for event in events:
            if event.get("event_type") != EVENT_STEP_COMPLETED:
                continue
            payload = event.get("payload", {})
            steps.append(int(event.get("step", 0)))
            gains.append(int(payload.get("step_outcome", {}).get("facts_gained", 0)))
        if steps:
            ax.plot(steps, gains, marker="o", label=label, alpha=0.8)
    ax.set_title("Marginal information gain per step")
    ax.set_xlabel("step")
    ax.set_ylabel("facts gained")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    path = out / "information_gain_curves.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_belief_entropy_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    """Belief entropy reduction over episode steps (logging v2)."""
    plt = _require_matplotlib()
    from mrf.logging.schema import EVENT_STEP_COMPLETED

    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        label = f"{manifest.get('strategy')}_s{manifest.get('seed')}"
        events = [
            json.loads(line)
            for line in (ep / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        ]
        steps: list[int] = []
        entropies: list[float] = []
        for event in events:
            if event.get("event_type") != EVENT_STEP_COMPLETED:
                continue
            belief = event.get("payload", {}).get("belief_state", {})
            if "entropy" not in belief:
                continue
            steps.append(int(event.get("step", 0)))
            entropies.append(float(belief["entropy"]))
        if steps:
            ax.plot(steps, entropies, marker="o", label=label, alpha=0.8)
    ax.set_title("Belief entropy over steps")
    ax.set_xlabel("step")
    ax.set_ylabel("entropy (bits)")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    path = out / "belief_entropy_curves.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_training_convergence(
    checkpoint_path: Path | str,
    *,
    output_path: Path | str | None = None,
) -> Path | None:
    """Plot training curve from training_curve.jsonl (tabular Q or DQN)."""
    plt = _require_matplotlib()
    ckpt = Path(checkpoint_path)
    summary = ckpt.parent / f"{ckpt.stem}_training_summary.json"
    curve = ckpt.parent / f"{ckpt.stem}_training_curve.jsonl"
    if not curve.is_file():
        return plot_learning_curve(checkpoint_path, output_path=output_path)

    episodes: list[dict[str, Any]] = [
        json.loads(line) for line in curve.read_text(encoding="utf-8").strip().splitlines()
    ]
    if not episodes:
        return None

    is_dqn = "loss" in episodes[0] or (
        summary.is_file()
        and json.loads(summary.read_text(encoding="utf-8")).get("strategy") == "dqn"
    )
    out = Path(output_path) if output_path else ckpt.parent / f"{ckpt.stem}_convergence.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    eps = [e["episode"] for e in episodes]

    if is_dqn:
        fig, axes = plt.subplots(2, 3, figsize=(14, 8))
        axes[0, 0].plot(eps, [e.get("total_reward", 0) for e in episodes])
        axes[0, 0].set_title("Reward per episode")
        losses = [e.get("loss") for e in episodes if e.get("loss") is not None]
        if losses:
            loss_eps = [e["episode"] for e in episodes if e.get("loss") is not None]
            axes[0, 1].plot(loss_eps, losses)
        axes[0, 1].set_title("Training loss")
        axes[0, 2].plot(eps, [e.get("epsilon", 0) for e in episodes])
        axes[0, 2].set_title("Epsilon")
        axes[1, 0].plot(eps, [e.get("critical_coverage", 0) for e in episodes])
        axes[1, 0].set_title("Critical coverage")
        axes[1, 1].plot(eps, [1.0 if e.get("success") else 0.0 for e in episodes])
        axes[1, 1].set_title("Success rate")
        axes[1, 2].plot(eps, [e.get("buffer_size", 0) for e in episodes])
        axes[1, 2].set_title("Replay buffer size")
    else:
        fig, axes = plt.subplots(2, 2, figsize=(10, 8))
        axes[0, 0].plot(eps, [e["total_reward"] for e in episodes])
        axes[0, 0].set_title("Reward per episode")
        axes[0, 1].plot(eps, [e["epsilon"] for e in episodes])
        axes[0, 1].set_title("Epsilon")
        axes[1, 0].plot(eps, [e.get("state_count", 0) for e in episodes])
        axes[1, 0].set_title("Q-table states")
        axes[1, 1].plot(eps, [e["steps"] for e in episodes])
        axes[1, 1].set_title("Steps per episode")

    for ax in axes.flat:
        ax.grid(alpha=0.3)
    title = "DQN training convergence" if is_dqn else "Tabular Q-learning convergence"
    fig.suptitle(title)
    fig.tight_layout()
    _save_figure(fig, out, dpi=150)
    plt.close(fig)
    return out


def plot_benchmark_training_overlay(
    sweep_root: Path | str,
    *,
    scenario_ids: tuple[str, ...] = ("tiny_office", "small_office", "stopping_voi"),
    output_path: Path | str | None = None,
) -> Path | None:
    """Overlay training curves for multiple scenarios on one figure (thesis showcase)."""
    import csv

    plt = _require_matplotlib()
    root = Path(sweep_root)
    series: dict[str, list[dict[str, Any]]] = {}
    for sid in scenario_ids:
        curve = root / sid / "q_learning" / "training" / f"{sid}_qlearning_training_curve.csv"
        if not curve.is_file():
            continue
        with curve.open(encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        if rows:
            series[sid] = rows
    if not series:
        return None

    out = (
        Path(output_path)
        if output_path
        else root / "figures" / "training_convergence_overlay.png"
    )
    out.parent.mkdir(parents=True, exist_ok=True)

    has_eval = any(
        any(r.get("eval_success") not in ("", None) for r in rows) for rows in series.values()
    )
    nrows = 3 if has_eval else 2
    fig, axes = plt.subplots(nrows, 1, figsize=(10, 3 * nrows), sharex=True)
    if nrows == 1:
        axes = [axes]

    labels = {
        "tiny_office": "Tiny Office (validation)",
        "small_office": "Small Office (training)",
        "stopping_voi": "Stopping VoI (construct)",
        "scan_tradeoff": "Scan tradeoff",
        "pivot_ambiguity": "Pivot ambiguity",
    }

    for sid, rows in series.items():
        eps = [int(r["episode"]) for r in rows]
        label = labels.get(sid, sid)
        axes[0].plot(eps, [float(r["total_reward"]) for r in rows], label=label, alpha=0.85)
        if has_eval:
            eval_eps = [int(r["episode"]) for r in rows if r.get("eval_success") not in ("", None)]
            eval_steps = [float(r["eval_steps"]) for r in rows if r.get("eval_steps") not in ("", None)]
            if eval_eps:
                axes[1].plot(eval_eps, eval_steps, "o-", label=label, alpha=0.85)
        ax_eps = axes[2] if has_eval else axes[1]
        ax_eps.plot(eps, [float(r["epsilon"]) for r in rows], label=label, alpha=0.85)

    axes[0].set_ylabel("Training reward")
    axes[0].set_title("Tabular Q-learning convergence by scenario difficulty")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.3)
    if has_eval:
        axes[1].set_ylabel("Greedy eval steps")
        axes[1].legend(fontsize=8)
        axes[1].grid(alpha=0.3)
    ax_eps.set_ylabel("Epsilon")
    ax_eps.set_xlabel("Training episode")
    ax_eps.legend(fontsize=8)
    ax_eps.grid(alpha=0.3)
    fig.tight_layout()
    _save_figure(fig, out, dpi=150)
    plt.close(fig)
    return out


def _load_step_events(episode_dir: Path) -> list[dict[str, Any]]:
    from mrf.logging.schema import EVENT_STEP_COMPLETED

    return [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        if json.loads(line).get("event_type") == EVENT_STEP_COMPLETED
    ]


def _action_label(action: dict[str, Any] | None) -> str:
    if not action:
        return "?"
    atype = action.get("type", "?")
    if atype == "stop":
        return "stop"
    if atype == "pivot":
        return f"pivot({action.get('target_host')})"
    return f"{atype}({action.get('target_subnet')})"


def plot_critical_discovery_timeline(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        label = manifest.get("strategy", "?")
        crit_step = None
        for event in _load_step_events(ep):
            if event.get("payload", {}).get("coverage", {}).get("critical", 0) >= 1.0:
                crit_step = int(event.get("step", 0))
                break
        if crit_step is not None:
            ax.bar(label, crit_step)
    ax.set_title("Critical discovery step by strategy")
    ax.set_ylabel("step")
    path = out / "critical_discovery_timeline.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_action_histogram(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    counts: dict[str, dict[str, int]] = {}
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        strat = manifest.get("strategy", "?")
        counts.setdefault(strat, {})
        for event in _load_step_events(ep):
            atype = event.get("payload", {}).get("action", {}).get("type", "?")
            counts[strat][atype] = counts[strat].get(atype, 0) + 1
    if not counts:
        return None
    action_types = sorted({a for c in counts.values() for a in c})
    strategies = sorted(counts)
    fig, ax = plt.subplots(figsize=(10, 4))
    width = 0.8 / max(len(strategies), 1)
    for i, strat in enumerate(strategies):
        vals = [counts[strat].get(a, 0) for a in action_types]
        x = [j + i * width for j in range(len(action_types))]
        ax.bar(x, vals, width=width, label=strat)
    ax.set_xticks([j + width * (len(strategies) - 1) / 2 for j in range(len(action_types))])
    ax.set_xticklabels(action_types, rotation=30, ha="right")
    ax.set_title("Action type counts by strategy")
    ax.legend(fontsize=7)
    path = out / "action_histogram.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_strategy_decision_overlay(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        return None
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    episodes: dict[str, Path] = {}
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        strat = manifest.get("strategy")
        if strat:
            episodes[strat] = ep
    baseline = episodes.get("human") or episodes.get("heuristic")
    if not baseline:
        return None
    base_actions = [_action_label(e.get("payload", {}).get("action")) for e in _load_step_events(baseline)]
    fig, ax = plt.subplots(figsize=(10, max(3, len(episodes) * 0.8)))
    y = 0
    for strat, ep in sorted(episodes.items()):
        actions = [_action_label(e.get("payload", {}).get("action")) for e in _load_step_events(ep)]
        colors = ["green" if i < len(base_actions) and a == base_actions[i] else "red" for i, a in enumerate(actions)]
        ax.barh([y] * len(actions), range(1, len(actions) + 1), color=colors, alpha=0.3)
        ax.text(-0.5, y, strat, va="center", fontsize=8)
        y += 1
    ax.set_title("Decision overlay vs oracle/human baseline (green=match)")
    ax.set_xlabel("step")
    path = out / "strategy_decision_overlay.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_heuristic_rule_timelines(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
    max_episodes: int = 3,
) -> list[Path]:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    plotted = 0
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        if plotted >= max_episodes:
            break
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        if manifest.get("strategy") != "heuristic":
            continue
        rules = [e.get("payload", {}).get("heuristic_rule", "?") for e in _load_step_events(ep)]
        if not rules:
            continue
        plotted += 1
        fig, ax = plt.subplots(figsize=(8, 2))
        steps = list(range(1, len(rules) + 1))
        ax.scatter(steps, [1] * len(rules), c="C0")
        for s, rule in zip(steps, rules):
            ax.annotate(str(rule), (s, 1), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8)
        ax.set_yticks([])
        ax.set_title(f"Heuristic rules — {manifest.get('episode_id')}")
        ax.set_xlabel("step")
        path = out / f"heuristic_rule_timeline_{manifest.get('strategy')}_s{manifest.get('seed')}.png"
        fig.tight_layout()
        _save_figure(fig, path, dpi=150)
        plt.close(fig)
        paths.append(path)
    return paths


def plot_q_margin_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
    max_episodes: int = 3,
) -> list[Path]:
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    plotted = 0
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        if plotted >= max_episodes:
            break
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        if manifest.get("strategy") != "q_learning":
            continue
        margins = []
        steps = []
        for event in _load_step_events(ep):
            ql = event.get("payload", {}).get("q_learning_context", {})
            if ql.get("margin") is not None:
                steps.append(int(event.get("step", 0)))
                margins.append(float(ql["margin"]))
        if not margins:
            continue
        plotted += 1
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.plot(steps, margins, marker="o")
        ax.set_title(f"Q margin — {manifest.get('episode_id')}")
        ax.set_xlabel("step")
        ax.set_ylabel("Q margin")
        path = out / f"q_margin_curve_{manifest.get('strategy')}_s{manifest.get('seed')}.png"
        fig.tight_layout()
        _save_figure(fig, path, dpi=150)
        plt.close(fig)
        paths.append(path)
    return paths


def plot_knowledge_graph_step(
    episode_dir: Path | str,
    *,
    step: int | None = None,
    output_path: Path | str | None = None,
) -> Path | None:
    """Simple subnet→host tree at a given step."""
    plt = _require_matplotlib()
    episode_dir = Path(episode_dir)
    from mrf.logging.schema import EVENT_STEP_COMPLETED

    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    if not step_events:
        return None
    target = step_events[-1] if step is None else next((e for e in step_events if e.get("step") == step), step_events[-1])
    hosts = target.get("payload", {}).get("cumulative", {}).get("discovered_host_ids", [])
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.axis("off")
    ax.set_title(f"Knowledge graph — step {target.get('step')}")
    text = "\n".join(f"• {h}" for h in hosts) or "(no hosts)"
    ax.text(0.1, 0.5, text, fontsize=10, family="monospace", va="center")
    out = Path(output_path) if output_path else episode_dir / f"knowledge_graph_step_{target.get('step')}.png"
    _save_figure(fig, out, dpi=150)
    plt.close(fig)
    return out


def plot_transfer_degradation(
    *,
    offline_summary: Path | str,
    live_summary: Path | str,
    output_dir: Path | str,
    metrics: tuple[str, ...] = ("critical_coverage", "step_count", "service_coverage"),
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    """Grouped bar chart: offline vs live per strategy and metric."""
    plt = _require_matplotlib()
    import numpy as np

    off = json.loads(Path(offline_summary).read_text(encoding="utf-8"))
    live = json.loads(Path(live_summary).read_text(encoding="utf-8"))
    strategies = sorted(set(off.get("strategies", {})) & set(live.get("strategies", {})))
    if not strategies:
        return None
    path_map = {
        "critical_coverage": ("coverage", "critical_mean"),
        "step_count": ("cost", "step_count_mean"),
        "service_coverage": ("coverage", "service_mean"),
        "facts_per_action": ("efficiency", "facts_per_action_mean"),
    }
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(1, len(metrics), figsize=(4 * len(metrics), 4), squeeze=False)
    x = np.arange(len(strategies))
    width = 0.35
    for ax, metric in zip(axes[0], metrics):
        keys = path_map.get(metric, ("coverage", "critical_mean"))

        def _val(summary: dict, strat: str) -> float:
            block = summary.get("strategies", {}).get(strat, {})
            v: Any = block
            for k in keys:
                v = v.get(k, 0) if isinstance(v, dict) else 0
            return float(v or 0)

        off_vals = [_val(off, s) for s in strategies]
        live_vals = [_val(live, s) for s in strategies]
        ax.bar(x - width / 2, off_vals, width, label="offline", color="#4c72b0")
        ax.bar(x + width / 2, live_vals, width, label="live", color="#dd8452")
        ax.set_xticks(x)
        ax.set_xticklabels(strategies, rotation=30, ha="right")
        ax.set_title(metric)
        ax.legend(fontsize=7)
    fig.suptitle("Transfer degradation (offline vs live)")
    fig.tight_layout()
    path = out / "transfer_degradation.png"
    _save_figure(fig, path, dpi=dpi)
    plt.close(fig)
    return path


def plot_holdout_transfer_degradation(
    holdout_report: dict[str, Any],
    *,
    output_path: Path | str,
    metric: str = "critical_coverage",
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    """Train vs holdout grouped bars per learner across holdout scenarios."""
    plt = _require_matplotlib()
    import numpy as np

    slices = holdout_report.get("slices") or {}
    if not slices:
        return None
    holdouts = list(slices.keys())
    learners: set[str] = set()
    for slice_data in slices.values():
        learners.update(slice_data.get("learners", {}))
    learners_list = sorted(learners)
    if not learners_list:
        return None

    fig, ax = plt.subplots(figsize=(max(8, len(holdouts) * 2.5), 5))
    n_groups = len(holdouts)
    n_learners = len(learners_list)
    width = 0.8 / max(n_learners, 1)
    x = np.arange(n_groups)
    colours = plt.cm.tab10(np.linspace(0, 1, max(n_learners, 1)))

    for li, learner in enumerate(learners_list):
        train_vals: list[float] = []
        hold_vals: list[float] = []
        for holdout in holdouts:
            detail = (
                slices[holdout]
                .get("learners", {})
                .get(learner, {})
                .get(metric, {})
            )
            train_vals.append(float(detail.get("train_mean") or 0))
            hold_vals.append(float(detail.get("holdout_mean") or 0))
        offset = (li - (n_learners - 1) / 2) * width
        ax.bar(
            x + offset - width / 4,
            train_vals,
            width / 2,
            label=f"{learner} train" if li == 0 else "_nolegend_",
            color=colours[li],
            alpha=0.55,
        )
        ax.bar(
            x + offset + width / 4,
            hold_vals,
            width / 2,
            label=f"{learner} holdout",
            color=colours[li],
            alpha=1.0,
            hatch="//",
        )

    ax.set_xticks(x)
    ax.set_xticklabels([h.replace("_v2", "") for h in holdouts], rotation=15, ha="right")
    ax.set_ylabel(metric)
    ax.set_title(f"Generalisation: train vs holdout ({metric})")
    ax.legend(fontsize=8, ncol=2)
    ax.set_ylim(0, 1.05 if metric == "critical_coverage" else None)
    fig.tight_layout()
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    _save_figure(fig, out, dpi=dpi)
    plt.close(fig)
    return out


def plot_reward_decomposition(
    episode_dir: Path | str,
    *,
    output_path: Path | str | None = None,
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    """Per-step reward component curves for one episode."""
    plt = _require_matplotlib()
    import json

    root = Path(episode_dir)
    metrics_path = root / "metrics.json"
    if not metrics_path.is_file():
        return None
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    series = metrics.get("reward_decomposition", {}).get("per_step", [])
    if not series:
        return None
    fig, ax = plt.subplots(figsize=(8, 4))
    steps = range(1, len(series) + 1)
    for key, color in (
        ("information", "#2ca02c"),
        ("cost", "#d62728"),
        ("redundancy", "#ff7f0e"),
        ("pivot", "#9467bd"),
    ):
        ax.plot(steps, [s.get(key, 0) for s in series], label=key, color=color)
    ax.set_xlabel("Step")
    ax.set_ylabel("Reward component")
    ax.set_title("Reward decomposition")
    ax.legend()
    fig.tight_layout()
    out = Path(output_path) if output_path else root / "reward_decomposition.png"
    _save_figure(fig, out, dpi=dpi)
    plt.close(fig)
    return out


def plot_behaviour_space_scatter(
    experiment_id: str,
    *,
    output_dir: Path | str,
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    """Scatter of episode length vs policy divergence by strategy."""
    plt = _require_matplotlib()
    metrics = _load_episode_metrics(experiment_id)
    if not metrics:
        return None
    fig, ax = plt.subplots(figsize=(7, 5))
    for row in metrics:
        strategy = row.get("strategy") or "unknown"
        steps = float(row.get("cost", {}).get("step_count") or 0)
        div = float(row.get("behaviour", {}).get("policy_divergence_rate") or 0)
        color = STRATEGY_COLORS.get(strategy, "#333333")
        ax.scatter(steps, div, c=color, label=strategy, alpha=0.7, edgecolors="none")
    handles, labels = ax.get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    ax.legend(by_label.values(), by_label.keys())
    ax.set_xlabel("Step count")
    ax.set_ylabel("Policy divergence rate")
    ax.set_title("Behaviour space")
    fig.tight_layout()
    out = Path(output_dir) / "behaviour_space_scatter.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    _save_figure(fig, out, dpi=dpi)
    plt.close(fig)
    return out


def plot_ladder_synthesis(
    campaign_summaries: dict[str, Path],
    *,
    output_path: Path | str,
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    """Cross-campaign Cliff's delta (heuristic vs q_learning) on critical_coverage."""
    plt = _require_matplotlib()
    import json

    labels: list[str] = []
    deltas: list[float] = []
    for label, path in sorted(campaign_summaries.items()):
        summary_path = Path(path)
        if not summary_path.is_file():
            continue
        analysis_path = summary_path.parent / "metrics" / "analysis_critical_coverage.json"
        if not analysis_path.is_file():
            continue
        analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
        pair = next(
            (
                p
                for p in analysis.get("pairwise_mann_whitney", [])
                if {p.get("left"), p.get("right")} == {"heuristic", "q_learning"}
            ),
            None,
        )
        if pair and pair.get("cliffs_delta") is not None:
            labels.append(label)
            deltas.append(float(pair["cliffs_delta"]))
    if not labels:
        return None
    fig, ax = plt.subplots(figsize=(max(8, len(labels) * 0.6), 4))
    colors = ["#2ca02c" if d >= 0 else "#d62728" for d in deltas]
    ax.barh(labels, deltas, color=colors)
    ax.axvline(0, color="#333", lw=0.8)
    ax.axvline(0.33, color="#888", ls="--", lw=0.8)
    ax.axvline(-0.33, color="#888", ls="--", lw=0.8)
    ax.set_xlabel("Cliff's delta (heuristic vs q_learning, critical_coverage)")
    ax.set_title("Ladder-wide effect synthesis")
    fig.tight_layout()
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    _save_figure(fig, out, dpi=dpi)
    plt.close(fig)
    return out


def plot_decision_sankey(
    episode_dir: Path | str,
    *,
    output_path: Path | str | None = None,
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    """Sankey-style action flow diagram from episode events."""
    plt = _require_matplotlib()
    from matplotlib.sankey import Sankey
    import json

    root = Path(episode_dir)
    events_path = root / "events.jsonl"
    if not events_path.is_file():
        return None
    events = [json.loads(line) for line in events_path.read_text(encoding="utf-8").strip().splitlines()]
    steps = [e for e in events if e.get("event_type") == "step_completed"]
    if len(steps) < 2:
        return None

    flows: dict[tuple[str, str], int] = {}
    prev = "start"
    for event in steps:
        action = event.get("payload", {}).get("action", {})
        label = action.get("type", "unknown")
        flows[(prev, label)] = flows.get((prev, label), 0) + 1
        prev = label
    flows[(prev, "stop")] = flows.get((prev, "stop"), 0) + 1

    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_axes([0.1, 0.1, 0.8, 0.8])
    sankey = Sankey(ax=ax, scale=0.01, offset=0.2, head_angle=120, margin=0.5)
    top_flows = sorted(flows.items(), key=lambda x: -x[1])[:6]
    for i, ((src, dst), count) in enumerate(top_flows):
        sankey.add(
            flows=[count, -count],
            labels=[f"{src}→{dst}", ""],
            orientations=[0, 0],
            patchlabel=f"{src}→{dst} ({count})",
        )
    try:
        sankey.finish()
    except ValueError:
        plt.close(fig)
        return None
    ax.set_title("Decision flow (top transitions)")
    out = Path(output_path) if output_path else root / "decision_sankey.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    _save_figure(fig, out, dpi=dpi)
    plt.close(fig)
    return out


def plot_policy_comparison(
    experiment_id: str,
    *,
    output_dir: Path | str,
    dpi: int = DEFAULT_FIGURE_DPI,
) -> Path | None:
    """Grouped bar chart comparing strategies on primary metrics."""
    plt = _require_matplotlib()
    import json

    summary_path = experiment_dir(experiment_id) / "summary.json"
    if not summary_path.is_file():
        return None
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    strategies = summary.get("strategies", {})
    if len(strategies) < 2:
        return None

    metrics = [
        ("critical", "coverage", "Critical coverage"),
        ("facts_per_action", "efficiency", "Facts/action"),
        ("step_count", "cost", "Steps"),
    ]
    fig, axes = plt.subplots(1, len(metrics), figsize=(4 * len(metrics), 4))
    if len(metrics) == 1:
        axes = [axes]
    names = sorted(strategies.keys())
    for ax, (key, block, title) in zip(axes, metrics):
        vals = []
        for s in names:
            d = strategies[s]
            if block == "coverage":
                vals.append(d.get("coverage", {}).get(f"{key}_mean", 0))
            elif block == "efficiency":
                vals.append(d.get("efficiency", {}).get(f"{key}_mean", 0))
            else:
                vals.append(d.get("cost", {}).get(f"{key}_mean", 0))
        colors = [STRATEGY_COLORS.get(s, "#333") for s in names]
        ax.bar(strategy_labels(names), vals, color=colors)
        ax.set_title(title)
        ax.tick_params(axis="x", rotation=45)
        ax.grid(axis="y", alpha=0.3)
    fig.suptitle("Policy comparison")
    fig.tight_layout()
    out = Path(output_dir) / "policy_comparison.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    _save_figure(fig, out, dpi=dpi)
    plt.close(fig)
    return out


def plot_strategy_violins(
    experiment_id: str,
    *,
    metrics: tuple[str, ...] | None = None,
    output_dir: Path | str | None = None,
    dpi: int = SCREEN_FIGURE_DPI,
) -> list[Path]:
    """Violin plots per metric (distribution shape vs boxplots)."""
    plt = _require_matplotlib()
    chosen = metrics or ("critical_coverage", "step_count", "regret_vs_oracle_steps")
    episode_metrics = _load_episode_metrics(experiment_id)
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for metric in chosen:
        grouped = _metric_series(episode_metrics, metric)
        strategies = sorted(grouped)
        if max((len(grouped[s]) for s in strategies), default=0) < 2:
            continue
        data = [grouped[s] for s in strategies]
        fig, ax = plt.subplots(figsize=(8, 4))
        parts = ax.violinplot(data, showmeans=True, showmedians=True)
        for idx, body in enumerate(parts["bodies"]):
            body.set_facecolor(STRATEGY_COLORS.get(strategies[idx], "#4c72b0"))
            body.set_alpha(0.7)
        ax.set_xticks(range(1, len(strategies) + 1))
        ax.set_xticklabels(strategy_labels(strategies))
        ax.set_title(_METRIC_LABELS.get(metric, metric))
        ax.set_ylabel(metric)
        ax.grid(axis="y", alpha=0.3)
        path = out / f"violin_{metric}.png"
        fig.tight_layout()
        _save_figure(fig, path, dpi=dpi)
        plt.close(fig)
        paths.append(path)
    return paths


def plot_dqn_training_diagnostics(
    checkpoint_path: Path | str,
    *,
    output_path: Path | str | None = None,
) -> Path | None:
    """Extended DQN training diagnostics including gradient norm when logged."""
    plt = _require_matplotlib()
    ckpt = Path(checkpoint_path)
    curve = ckpt.parent / f"{ckpt.stem}_training_curve.jsonl"
    if not curve.is_file():
        return None
    episodes = [json.loads(line) for line in curve.read_text(encoding="utf-8").strip().splitlines()]
    if not episodes or "loss" not in episodes[0]:
        return None
    out = Path(output_path) if output_path else ckpt.parent / f"{ckpt.stem}_dqn_diagnostics.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    eps = [e["episode"] for e in episodes]
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    axes[0, 0].plot(eps, [e.get("total_reward", 0) for e in episodes])
    axes[0, 0].set_title("Episode reward")
    loss_eps = [e["episode"] for e in episodes if e.get("loss") is not None]
    losses = [e["loss"] for e in episodes if e.get("loss") is not None]
    if losses:
        axes[0, 1].plot(loss_eps, losses)
    axes[0, 1].set_title("TD loss")
    axes[1, 0].plot(eps, [e.get("critical_coverage", 0) for e in episodes])
    axes[1, 0].set_title("Critical coverage")
    grad_eps = [e["episode"] for e in episodes if e.get("grad_norm") is not None]
    grads = [e["grad_norm"] for e in episodes if e.get("grad_norm") is not None]
    if grads:
        axes[1, 1].plot(grad_eps, grads)
        axes[1, 1].set_title("Gradient norm")
    else:
        axes[1, 1].plot(eps, [e.get("buffer_size", 0) for e in episodes])
        axes[1, 1].set_title("Replay buffer size")
    for ax in axes.flat:
        ax.grid(alpha=0.3)
    fig.suptitle("DQN training diagnostics")
    fig.tight_layout()
    _save_figure(fig, out, dpi=150)
    plt.close(fig)
    return out


def plot_learner_ranking_matrix(
    campaign_summaries: dict[str, dict[str, Any]],
    *,
    metric: str = "critical_coverage",
    output_path: Path | str,
) -> Path | None:
    """Cross-scenario heatmap: which learner wins per tier."""
    plt = _require_matplotlib()
    import numpy as np

    scenarios: list[str] = []
    learners = ("heuristic", "q_learning", "dqn")
    matrix: list[list[float]] = []
    for campaign_id, summary in sorted(campaign_summaries.items()):
        if campaign_id.startswith("lec_"):
            scenario = campaign_id.replace("lec_", "").split("_obs_")[0]
        else:
            scenario = campaign_id
            for prefix in (
                "exp02_heuristic_",
                "exp03_tabular_",
                "exp05_constructs_",
                "exp04_deep_",
            ):
                if campaign_id.startswith(prefix):
                    scenario = campaign_id[len(prefix) :]
                    break
        if scenario in scenarios:
            continue
        scenarios.append(scenario)
        strategies = summary.get("strategies", {})
        row: list[float] = []
        for learner in learners:
            block = strategies.get(learner, {})
            if metric == "critical_coverage":
                val = block.get("coverage", {}).get("critical_mean", 0.0)
            elif metric == "step_count":
                val = block.get("cost", {}).get("step_count_mean", 0.0)
            else:
                val = block.get("stopping", {}).get("regret_vs_oracle_steps_mean", 0.0)
            row.append(float(val or 0.0))
        matrix.append(row)
    if not matrix:
        return None
    data = np.array(matrix)
    fig, ax = plt.subplots(figsize=(max(6, len(learners)), max(4, len(scenarios) * 0.35)))
    im = ax.imshow(data, aspect="auto", cmap="YlOrRd" if metric != "step_count" else "YlOrRd_r")
    ax.set_xticks(range(len(learners)))
    ax.set_xticklabels(learners)
    ax.set_yticks(range(len(scenarios)))
    ax.set_yticklabels(scenarios, fontsize=8)
    ax.set_title(f"Learner ranking matrix — {metric}")
    fig.colorbar(im, ax=ax, fraction=0.046)
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    _save_figure(fig, out, dpi=150)
    plt.close(fig)
    return out


def plot_regret_curves(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    """Cumulative regret vs oracle steps over episode timeline."""
    plt = _require_matplotlib()
    root = experiment_dir(experiment_id) / "episodes"
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 4))
    plotted = False
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        strategy = manifest.get("strategy", "?")
        steps: list[int] = []
        regrets: list[float] = []
        cum = 0.0
        for event in _load_step_events(ep):
            stopping = event.get("payload", {}).get("stopping_context", {})
            regret = stopping.get("regret_vs_oracle_steps")
            if regret is None:
                continue
            cum = max(cum, float(regret))
            steps.append(int(event.get("step", 0)))
            regrets.append(cum)
        if regrets:
            ax.plot(steps, regrets, label=f"{strategy} s{manifest.get('seed')}", alpha=0.7)
            plotted = True
    if not plotted:
        plt.close(fig)
        return None
    ax.set_xlabel("step")
    ax.set_ylabel("cumulative regret vs oracle")
    ax.set_title(f"Regret curves — {experiment_id}")
    ax.legend(fontsize=7, ncol=2)
    ax.grid(alpha=0.3)
    path = out / "regret_curves.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path


def plot_encoder_iv_comparison(
    synthesis_rows: list[dict[str, Any]],
    *,
    output_path: Path | str,
    metric: str = "critical_coverage",
) -> Path | None:
    """Paired obs_v1 vs obs_v2 slope plot for encoder IV."""
    plt = _require_matplotlib()
    if not synthesis_rows:
        return None
    fig, ax = plt.subplots(figsize=(8, 6))
    for row in synthesis_rows:
        ax.scatter(row.get("obs_v1", 0), row.get("obs_v2", 0), s=60)
        ax.annotate(row.get("label", ""), (row.get("obs_v1", 0), row.get("obs_v2", 0)), fontsize=7)
    lims = [0, 1.05]
    ax.plot(lims, lims, "k--", alpha=0.4, label="parity")
    ax.set_xlim(lims)
    ax.set_ylim(lims)
    ax.set_xlabel(f"obs_v1 {metric}")
    ax.set_ylabel(f"obs_v2 {metric}")
    ax.set_title("Encoder IV comparison")
    ax.legend()
    ax.grid(alpha=0.3)
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    _save_figure(fig, out, dpi=150)
    plt.close(fig)
    return out


def plot_behaviour_mds(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
) -> Path | None:
    """Classical MDS on action-sequence Levenshtein distances (behaviour fingerprints)."""
    plt = _require_matplotlib()
    from mrf.analysis.behaviour import action_sequence_from_events, trajectory_distance

    root = experiment_dir(experiment_id) / "episodes"
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id / "figures"
    out.mkdir(parents=True, exist_ok=True)

    episodes: list[tuple[list[str], str]] = []
    for ep in sorted(p for p in root.iterdir() if p.is_dir())[:40]:
        events_path = ep / "events.jsonl"
        manifest_path = ep / "manifest.json"
        if not events_path.is_file() or not manifest_path.is_file():
            continue
        events = [
            json.loads(line)
            for line in events_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        seq = action_sequence_from_events(events)
        episodes.append((seq, manifest.get("strategy", "?")))

    if len(episodes) < 3:
        return None

    n = len(episodes)
    dist = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = trajectory_distance(episodes[i][0], episodes[j][0])
            dist[i][j] = dist[j][i] = d

    # Classical MDS (Torgerson-Gower)
    import numpy as np

    d_sq = np.square(np.array(dist, dtype=float))
    n_obs = d_sq.shape[0]
    h = np.eye(n_obs) - np.ones((n_obs, n_obs)) / n_obs
    b = -0.5 * h @ d_sq @ h
    eigvals, eigvecs = np.linalg.eigh(b)
    order = np.argsort(eigvals)[::-1]
    pos = eigvals[order] > 1e-9
    if pos.sum() < 2:
        return None
    vals = np.maximum(eigvals[order][pos][:2], 0.0)
    vecs = eigvecs[:, order][:, pos][:, :2]
    coords = vecs * np.sqrt(vals)

    fig, ax = plt.subplots(figsize=(7, 6))
    strategies = sorted({label for _, label in episodes})
    colours = plt.cm.tab10(np.linspace(0, 1, max(len(strategies), 1)))
    colour_map = {s: colours[i % len(colours)] for i, s in enumerate(strategies)}
    for idx, (_, label) in enumerate(episodes):
        ax.scatter(
            coords[idx, 0],
            coords[idx, 1],
            color=colour_map.get(label, "gray"),
            alpha=0.75,
            s=40,
        )
    for strategy in strategies:
        ax.scatter([], [], color=colour_map[strategy], label=strategy, s=40)
    ax.set_title(f"Behaviour MDS — {experiment_id}")
    ax.set_xlabel("MDS dimension 1")
    ax.set_ylabel("MDS dimension 2")
    ax.legend(title="Strategy", fontsize=8)
    ax.grid(alpha=0.3)
    path = out / "behaviour_mds.png"
    fig.tight_layout()
    _save_figure(fig, path, dpi=150)
    plt.close(fig)
    return path

