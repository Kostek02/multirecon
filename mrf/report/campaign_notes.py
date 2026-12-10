"""Short operator notes from a finished campaign."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[2]

_ANOMALY_RULES: list[tuple[str, str, str]] = [
    (
        "critical_without_exploit",
        "note",
        lambda m: m.get("coverage", {}).get("critical", 0) >= 1.0
        and not m.get("downstream_utility", {}).get("success"),
    ),
    (
        "budget_exhausted_with_regret",
        "warning",
        lambda m: m.get("stopping", {}).get("termination_reason") == "budget_exhausted"
        and (m.get("stopping", {}).get("regret_vs_oracle_steps") or 0) > 0,
    ),
    (
        "high_marginal_post_critical",
        "note",
        lambda m: (m.get("stopping", {}).get("marginal_value_post_critical") or 0) > 2,
    ),
    (
        "high_redundant_scan",
        "note",
        lambda m: (m.get("behaviour", {}).get("redundant_scan_rate") or 0) > 0.3,
    ),
    (
        "policy_divergence_high",
        "warning",
        lambda m: (m.get("behaviour", {}).get("policy_divergence_rate") or 0) > 0.5,
    ),
]


def _load_campaign_summary(campaign_dir: Path) -> dict[str, Any]:
    path = campaign_dir / "campaign_summary.json"
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def _load_episode_metrics(campaign_dir: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    eps_root = campaign_dir / "episodes"
    if not eps_root.is_dir():
        for exp_eps in campaign_dir.glob("*/episodes"):
            if exp_eps.is_dir():
                eps_root = exp_eps
                break
    if not eps_root.is_dir():
        return rows
    for ep in sorted(p for p in eps_root.iterdir() if p.is_dir()):
        mp = ep / "metrics.json"
        if mp.is_file():
            rows.append(json.loads(mp.read_text(encoding="utf-8")))
    return rows


def _strategy_ordering(summary: dict[str, Any], metric_path: tuple[str, ...]) -> list[tuple[str, float]]:
    strategies = summary.get("strategies", {})
    ordering: list[tuple[str, float]] = []
    for name, block in strategies.items():
        val: Any = block
        for key in metric_path:
            val = val.get(key, {}) if isinstance(val, dict) else 0
        ordering.append((name, float(val or 0)))
    return sorted(ordering, key=lambda x: -x[1])


def _detect_anomalies(metrics_rows: list[dict[str, Any]]) -> list[str]:
    findings: list[str] = []
    for row in metrics_rows:
        ep = row.get("episode_id", "?")
        strat = row.get("strategy", "?")
        for rule_id, severity, fn in _ANOMALY_RULES:
            if fn(row):
                findings.append(f"- [{severity}] `{rule_id}` — {strat} / {ep}")
    return findings


def _threats_to_validity(campaign_dir: Path, summary: dict[str, Any]) -> list[str]:
    threats: list[str] = []
    campaign_yaml = campaign_dir / "campaign.yaml"
    phase = "exploratory"
    if campaign_yaml.is_file():
        import yaml

        raw = yaml.safe_load(campaign_yaml.read_text(encoding="utf-8")) or {}
        phase = (raw.get("campaign") or {}).get("phase", phase)
    if phase == "confirmatory":
        threats.append("Confirmatory phase: preregistered protocol applies; n=1 is descriptive replication only.")
    else:
        threats.append("Exploratory phase: findings are hypothesis-generating, not confirmatory.")
    n = summary.get("episode_count", 0)
    if n < 5:
        threats.append(f"Low sample size (n={n}): inferential statistics not warranted.")
    threats.append("Single-path topology: strategy ordering may not generalise to branching families.")
    threats.append("Offline fixtures: sim-to-real transfer requires triangulation chapter evidence.")
    return threats


def build_divergence_digest(campaign_dir: Path) -> str:
    lines = [
        f"# Divergence digest — {campaign_dir.name}",
        "",
        "| Strategy | Episode | First divergence step | Action | Regret | Policy divergence |",
        "| -------- | ------- | --------------------: | ------ | -----: | ----------------: |",
    ]
    eps_root = campaign_dir / "episodes"
    if not eps_root.is_dir():
        for exp_eps in campaign_dir.glob("*/episodes"):
            if exp_eps.is_dir():
                eps_root = exp_eps
                break
    if not eps_root.is_dir():
        return "\n".join(lines + ["", "(no episodes)"])
    for ep in sorted(p for p in eps_root.iterdir() if p.is_dir()):
        mp = ep / "metrics.json"
        if not mp.is_file():
            continue
        m = json.loads(mp.read_text(encoding="utf-8"))
        story = ep / "episode_story.md"
        div_step = "—"
        action = "—"
        if story.is_file():
            for line in story.read_text(encoding="utf-8").splitlines():
                if "divergence" in line.lower() and "step" in line.lower():
                    div_step = line.strip().split(":")[-1].strip()
                if "diverged action" in line.lower():
                    action = line.strip().split(":")[-1].strip()
        lines.append(
            f"| {m.get('strategy', '?')} | {m.get('episode_id', ep.name)} | {div_step} | {action} | "
            f"{m.get('stopping', {}).get('regret_vs_oracle_steps', '—')} | "
            f"{m.get('behaviour', {}).get('policy_divergence_rate', '—')} |"
        )
    lines.append("")
    return "\n".join(lines)


def build_lab_notes(campaign_id: str, *, campaign_dir: Path | None = None) -> str:
    root = campaign_dir if campaign_dir is not None else _REPO_ROOT / "results" / campaign_id
    if not root.is_dir():
        raise FileNotFoundError(f"Campaign not found: {root}")
    summary = _load_campaign_summary(root)
    metrics_rows = _load_episode_metrics(root)
    strategies = summary.get("strategies", {})

    crit_order = _strategy_ordering(summary, ("coverage", "critical_mean"))
    step_order = _strategy_ordering(summary, ("cost", "step_count_mean"))
    regret_vals = [
        (r.get("strategy"), r.get("stopping", {}).get("regret_vs_oracle_steps"))
        for r in metrics_rows
        if r.get("stopping", {}).get("regret_vs_oracle_steps") is not None
    ]

    lines = [
        f"# Campaign notes — {campaign_id}",
        "",
        "## Executive summary",
        "",
    ]
    if crit_order:
        best = crit_order[0]
        lines.append(f"- Best critical coverage: **{best[0]}** ({best[1]:.2f})")
    if step_order:
        shortest = min(step_order, key=lambda x: x[1])
        lines.append(f"- Shortest mean episode: **{shortest[0]}** ({shortest[1]:.1f} steps)")
    lines.append(f"- Episodes analysed: {len(metrics_rows)}")
    lines.append(f"- Strategies: {', '.join(sorted(strategies)) or '—'}")
    if regret_vals:
        avg_regret = sum(v for _, v in regret_vals) / len(regret_vals)
        lines.append(f"- Mean regret vs oracle: {avg_regret:.1f} steps")

    lines.extend(["", "## What happened", ""])
    lines.append("**Critical coverage ordering:** " + ", ".join(f"{s}={v:.2f}" for s, v in crit_order))
    lines.append("**Step count ordering:** " + ", ".join(f"{s}={v:.1f}" for s, v in step_order))

    lines.extend(["", "## Information dynamics", ""])
    for row in metrics_rows[:5]:
        info = row.get("information", {})
        lines.append(
            f"- {row.get('strategy')}/{row.get('episode_id', '?')}: "
            f"velocity={info.get('coverage_velocity', '—')}, "
            f"plateau={row.get('behaviour', {}).get('plateau_duration', '—')}, "
            f"last_new_info={info.get('time_to_last_new_information', '—')}"
        )

    lines.extend(["", "## Budget waste", ""])
    waste = [
        r for r in metrics_rows
        if r.get("stopping", {}).get("termination_reason") == "budget_exhausted"
    ]
    if waste:
        for r in waste:
            lines.append(
                f"- {r.get('strategy')}: budget exhausted, regret={r.get('stopping', {}).get('regret_vs_oracle_steps')}"
            )
    else:
        lines.append("- No budget-exhausted episodes.")

    lines.extend(["", "## Unexpected findings", ""])
    anomalies = _detect_anomalies(metrics_rows)
    lines.extend(anomalies if anomalies else ["- None flagged by anomaly rules."])

    lines.extend(["", "## Threats to validity", ""])
    for t in _threats_to_validity(root, summary):
        lines.append(f"- {t}")

    lines.extend(["", "## Drill-down", ""])
    lines.append("- Per-episode: `episodes/*/episode_story.md`")
    lines.append("- Divergence table: `reports/divergence_digest.md`")
    lines.append("")
    return "\n".join(lines)


def write_campaign_lab_notes(campaign_id: str, output_dir: Path | str | None = None) -> Path:
    out_dir = Path(output_dir) if output_dir else _REPO_ROOT / "results" / campaign_id
    notes_path = out_dir / "lab_notes.md"
    notes_path.write_text(build_lab_notes(campaign_id, campaign_dir=out_dir), encoding="utf-8")
    reports = out_dir / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    (reports / "divergence_digest.md").write_text(
        build_divergence_digest(out_dir), encoding="utf-8"
    )
    return notes_path
