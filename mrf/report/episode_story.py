"""Unified human-readable episode narrative — synthesises logs into one story."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.logging.schema import EVENT_EPISODE_FINISHED, EVENT_STEP_COMPLETED


def _format_action(action: dict[str, Any] | None) -> str:
    if not action:
        return "—"
    atype = action.get("type", "?")
    if atype == "stop":
        return "stop"
    if atype == "pivot":
        return f"pivot({action.get('target_host')})"
    return f"{atype}({action.get('target_subnet')})"


def _load_metrics(episode_dir: Path) -> dict[str, Any]:
    path = episode_dir / "metrics.json"
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def describe_episode_story(episode_dir: Path | str) -> str:
    root = Path(episode_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    events = [
        json.loads(line)
        for line in (root / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        if line.strip()
    ]
    steps = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    finished = next((e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED), None)
    metrics = _load_metrics(root)

    strategy = manifest.get("strategy", "?")
    if strategy == "human":
        strategy_display = "oracle (scripted validator path)"
    else:
        strategy_display = strategy

    lines = [
        f"# Episode story — {manifest.get('episode_id', root.name)}",
        "",
        f"**Strategy:** {strategy_display} | **Scenario:** {manifest.get('scenario_id')} | "
        f"**Seed:** {manifest.get('seed')}",
        "",
        "> Single-page episode narrative. Source of truth: `events.jsonl`. "
        "Drill-down: `heuristic_reasoning.md`, `q_learning_postmortem.md`.",
        "",
    ]

    # Episode summary from metrics
    lines.extend(["## Episode summary", ""])
    if metrics:
        cov = metrics.get("coverage", {})
        stopping = metrics.get("stopping", {})
        eff = metrics.get("efficiency", {})
        downstream = metrics.get("downstream_utility", {})
        lines.append(
            f"- Critical coverage: **{cov.get('critical', '—')}** | "
            f"Service: **{cov.get('service', '—')}** | Steps: **{metrics.get('cost', {}).get('step_count', '—')}**"
        )
        regret = stopping.get("regret_vs_oracle_steps")
        if regret is not None:
            lines.append(f"- Regret vs oracle: **{regret}** steps")
        align = metrics.get("recon", {}).get("oracle_alignment_score")
        if align is not None:
            lines.append(f"- Oracle alignment: **{align}**")
        lines.append(
            f"- Exploitation success: **{downstream.get('success', '—')}** | "
            f"Facts/action: **{eff.get('facts_per_action', '—')}**"
        )
        term = stopping.get("termination_reason")
        if term:
            voluntary = stopping.get("voluntary_stop", False)
            lines.append(
                f"- Termination: **{term}**"
                + (" (voluntary stop)" if voluntary else " (not voluntary)")
            )
    elif finished:
        fp = finished.get("payload", {})
        fc = fp.get("final_coverage", {})
        lines.append(
            f"- Ended after {fp.get('step_count')} steps "
            f"(critical={fc.get('critical', 0):.2f}, reason={fp.get('termination_reason')})"
        )
    lines.append("")

    # Timeline
    lines.extend(["## Timeline", "", "| Step | Action | Δfacts | Critical | Reward | Note |", "| ---: | ------ | -----: | -------- | -----: | ---- |"])
    cumulative_facts = 0
    for event in steps:
        payload = event.get("payload", {})
        step = event.get("step")
        action = _format_action(payload.get("action"))
        delta = payload.get("knowledge_delta", {})
        step_facts = (
            len(delta.get("new_hosts", []))
            + len(delta.get("new_services", []))
            + len(delta.get("subnets_unlocked", []))
        )
        cumulative_facts += step_facts
        cov = payload.get("coverage", {})
        critical = cov.get("critical", "—")
        reward = payload.get("reward", {})
        total_r = reward.get("total") if isinstance(reward, dict) else reward
        note_parts: list[str] = []
        if payload.get("redundant"):
            note_parts.append("redundant")
        if payload.get("information_plateau"):
            note_parts.append("plateau")
        trace = payload.get("decision_trace", {})
        if trace.get("rule"):
            note_parts.append(trace["rule"])
        lines.append(
            f"| {step} | `{action}` | {step_facts} | {critical} | {total_r} | {', '.join(note_parts) or '—'} |"
        )
    lines.append("")

    # Knowledge growth
    lines.extend(["## Knowledge growth", ""])
    lines.append(f"Total new facts discovered: **{cumulative_facts}**")
    recon = metrics.get("recon", {})
    if recon.get("discovery_latency") is not None:
        lines.append(f"First critical asset at step: **{recon['discovery_latency']}**")
    if recon.get("time_to_first_pivot") is not None:
        lines.append(f"First pivot at step: **{recon['time_to_first_pivot']}**")
    lines.append("")

    # Stopping rationale
    lines.extend(["## Stopping rationale", ""])
    stop_reason = "—"
    if finished:
        term = finished.get("payload", {}).get("termination_reason")
        if term == "budget_exhausted":
            stop_reason = (
                "Budget exhausted before voluntary stop. "
                "See steps-after-critical and regret metrics for over-reconnaissance."
            )
        elif term == "stop":
            for event in reversed(steps):
                if event.get("payload", {}).get("action", {}).get("type") == "stop":
                    trace = event.get("payload", {}).get("decision_trace", {})
                    stop_reason = (
                        trace.get("stop_rationale")
                        or trace.get("rule")
                        or "voluntary stop"
                    )
                    break
        else:
            stop_reason = str(term)
    stopping = metrics.get("stopping", {})
    sac = stopping.get("steps_after_critical")
    if sac is not None:
        stop_reason += f" | Steps after critical: {sac}"
    lines.append(stop_reason)
    lines.append("")

    # Action justification (strategy-specific)
    lines.extend(["## Action justification", ""])
    if strategy == "heuristic":
        lines.append("See [heuristic_reasoning.md](heuristic_reasoning.md) for full R1–R7 trace.")
    elif strategy == "q_learning":
        lines.append("See [q_learning_postmortem.md](q_learning_postmortem.md) for Q-values per step.")
    elif strategy == "human":
        lines.append("Scripted validator-optimal path — see campaign `reports/oracle_path.md`.")
    else:
        lines.append("Baseline strategy — minimal reconnaissance.")
    lines.append("")

    # Oracle comparison
    if metrics.get("stopping", {}).get("regret_vs_oracle_steps") is not None:
        lines.extend(
            [
                "## Oracle comparison",
                "",
                f"Regret vs validator oracle: **{metrics['stopping']['regret_vs_oracle_steps']}** extra steps.",
                "See [episode_explanation.md](episode_explanation.md) for divergence detail.",
                "",
            ]
        )

    # Redundant actions
    red_rate = metrics.get("redundancy", {}).get("redundancy_rate")
    if red_rate is not None:
        plateau_steps = [
            int(e.get("step", 0))
            for e in steps
            if e.get("payload", {}).get("information_plateau")
        ]
        lines.extend(["## Redundancy", ""])
        lines.append(f"Redundancy rate: **{red_rate}**")
        if plateau_steps:
            lines.append(f"Information plateau at steps: {plateau_steps}")
        lines.append("")

    lines.extend(
        [
            "## Related artefacts",
            "",
            "- [decision_timeline.md](decision_timeline.md) — per-step rationale",
            "- [episode_explanation.md](episode_explanation.md) — causal synthesis",
            "- [narrative.md](narrative.md) — ASCII step dump",
            "- [metrics.json](metrics.json) — recomputed metrics (authoritative aggregates)",
            "",
        ]
    )
    return "\n".join(lines)


def write_episode_story(episode_dir: Path | str) -> Path:
    root = Path(episode_dir)
    out = root / "episode_story.md"
    out.write_text(describe_episode_story(root), encoding="utf-8")
    return out


def write_all_episode_stories(episodes_root: Path | str) -> list[Path]:
    root = Path(episodes_root)
    written: list[Path] = []
    if not root.is_dir():
        return written
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        if (ep / "events.jsonl").is_file():
            written.append(write_episode_story(ep))
    return written
