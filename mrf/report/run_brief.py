"""Campaign-level research brief for human readers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _load_summary(campaign_dir: Path) -> dict[str, Any] | None:
    for rel in ("campaign_summary.json", "metrics/summary.json", "summary.json"):
        path = campaign_dir / rel
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    for metrics in campaign_dir.glob("*/metrics/summary.json"):
        return json.loads(metrics.read_text(encoding="utf-8"))
    return None


def build_research_brief(campaign_dir: Path) -> str:
    campaign_id = campaign_dir.name
    summary = _load_summary(campaign_dir) or {}
    strategies = summary.get("strategies", {})
    lines = [
        f"# Research brief — {campaign_id}",
        "",
        f"Episodes: **{summary.get('episode_count', '?')}** | Schema: {summary.get('schema_version', '—')}",
        "",
        "> Start here. This page summarises the campaign without reading JSON.",
        "",
        "## Top findings",
        "",
    ]
    if strategies:
        best_crit = max(strategies.items(), key=lambda x: x[1].get("coverage", {}).get("critical_mean", 0))
        fewest_steps = min(
            ((k, v) for k, v in strategies.items() if v.get("coverage", {}).get("critical_mean", 0) >= 0.99),
            key=lambda x: x[1].get("cost", {}).get("step_count_mean", 999),
            default=(None, None),
        )
        if best_crit[0]:
            lines.append(f"- Highest critical coverage: **{best_crit[0]}** ({best_crit[1].get('coverage', {}).get('critical_mean', '—')})")
        if fewest_steps[0]:
            lines.append(
                f"- Fewest steps at full critical: **{fewest_steps[0]}** "
                f"({fewest_steps[1].get('cost', {}).get('step_count_mean', '—')} steps)"
            )
        if "no_recon" in strategies and strategies["no_recon"].get("coverage", {}).get("critical_mean", 1) == 0:
            lines.append("- `no_recon` floor confirmed (critical=0) — H1 discriminability OK")
    else:
        lines.append("- No strategy summary available — re-run campaign pipeline.")

    lines.extend(
        [
            "",
            "## Strategy summary",
            "",
            "| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |",
            "| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |",
        ]
    )
    for name, data in sorted(strategies.items()):
        steps = data.get("cost", {}).get("step_count_mean", "—")
        crit = data.get("coverage", {}).get("critical_mean", "—")
        svc = data.get("coverage", {}).get("service_mean", "—")
        fpa = data.get("efficiency", {}).get("facts_per_action_mean", "—")
        regret = data.get("stopping", {}).get("regret_vs_oracle_steps_mean", "—")
        exploit = data.get("downstream_utility", {}).get("success_rate", "—")
        sac = data.get("stopping", {}).get("steps_after_critical_mean", "—")
        lines.append(f"| {name} | {steps} | {crit} | {svc} | {fpa} | {regret} | {exploit} | {sac} |")
    figures_note = ""
    if (campaign_dir / "figures" / "dashboard.png").is_file():
        figures_note = "\n- [figures/dashboard.png](figures/dashboard.png) — strategy comparison dashboard\n"
    lines.extend(
        [
            "",
            "## Read next",
            "",
            "- [reports/campaign_summary.md](reports/campaign_summary.md) — prose summary",
            "- [reports/oracle_path.md](reports/oracle_path.md) — optimal path",
            "- [reports/strategy_diff.md](reports/strategy_diff.md) — alignment vs oracle",
            "- [reports/stopping_analysis.md](reports/stopping_analysis.md) — stop behaviour",
            "- `episodes/*/episode_story.md` — unified per-episode narrative",
            "- [reports/visual_summary.md](reports/visual_summary.md) — figures index",
            figures_note.rstrip(),
            "- `episodes/{strategy}/decision_timeline.md` — per-step decisions",
            "",
            "## Notes",
            "",
            "Confirmatory freeze protocol: `experiments/protocols/confirmatory_v3_0_0.yaml`.",
            "Offline campaigns: n=100 per learner strategy; live H8: n=30. "
            "`human`/`oracle` is n=1 and excluded from pairwise tests. "
            "Inferential tables: `tables/tables_inferential.md`; cite pack: `results/report/STATS.md`.",
            "",
        ]
    )
    return "\n".join(line for line in lines if line is not None)


def write_research_brief(campaign_dir: Path) -> Path:
    out = campaign_dir / "research_brief.md"
    out.write_text(build_research_brief(campaign_dir), encoding="utf-8")
    return out


def write_campaign_summary_md(campaign_dir: Path) -> Path:
    """Prose campaign summary in reports/."""
    summary = _load_summary(campaign_dir) or {}
    reports = campaign_dir / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    out = reports / "campaign_summary.md"
    lines = [
        f"# Campaign summary — {campaign_dir.name}",
        "",
        f"Episode count: {summary.get('episode_count', '?')}",
        "",
    ]
    for name, data in sorted((summary.get("strategies") or {}).items()):
        lines.append(f"## {name}")
        lines.append(f"- Critical coverage mean: {data.get('coverage', {}).get('critical_mean')}")
        lines.append(f"- Step count mean: {data.get('cost', {}).get('step_count_mean')}")
        lines.append("")
    out.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return out
