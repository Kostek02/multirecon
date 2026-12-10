"""Research-readable episode narratives (markdown)."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.experiment.describe_episode import describe_episode
from mrf.logging.schema import EVENT_STEP_COMPLETED


def describe_episode_markdown(episode_dir: Path | str, *, verbose: bool = True) -> str:
    """Build markdown narrative from episode logs."""
    root = Path(episode_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    events = [
        json.loads(line)
        for line in (root / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]

    lines = [
        f"# Episode narrative: {manifest.get('episode_id')}",
        "",
        f"- **Strategy:** {manifest.get('strategy')}",
        f"- **Scenario:** {manifest.get('scenario_id')}",
        f"- **Seed:** {manifest.get('seed')}",
        f"- **Backend:** {manifest.get('backend_mode')}",
        "",
        "## Step trace",
        "",
        "| Step | Action | Facts | Critical | Rule / policy | Notes |",
        "| ---- | ------ | ----- | -------- | ------------- | ----- |",
    ]

    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = event.get("payload", {})
        action = payload.get("action", {})
        atype = action.get("type", "?")
        target = action.get("target_subnet") or action.get("target_host") or ""
        action_str = f"{atype}({target})" if target else atype
        outcome = payload.get("step_outcome", {})
        facts = outcome.get("facts_gained", 0)
        crit = payload.get("coverage", {}).get("critical", 0)
        trace = payload.get("decision_trace", {})
        note_parts: list[str] = []
        if payload.get("redundant"):
            note_parts.append("redundant")
        if trace.get("strategy") == "heuristic":
            preds = trace.get("predicates", {})
            note_parts.append(f"cat={preds.get('catalogue_completion_pct')}")
        if trace.get("strategy") == "q_learning" and trace.get("unseen_state"):
            note_parts.append("unseen_state")
        rule = trace.get("rule") or (
            f"Q margin={trace.get('margin')}" if trace.get("margin") is not None else "—"
        )
        lines.append(
            f"| {event.get('step')} | {action_str} | {facts} | {crit:.2f} | {rule} | {', '.join(note_parts) or '—'} |"
        )

    lines.extend(["", "## ASCII summary", "", "```"])
    lines.append(describe_episode(root, verbose=verbose))
    lines.append("```")
    lines.append("")
    return "\n".join(lines)


def write_episode_narrative(episode_dir: Path | str) -> Path:
    root = Path(episode_dir)
    out = root / "narrative.md"
    out.write_text(describe_episode_markdown(root), encoding="utf-8")
    return out


def write_all_episode_narratives(episodes_root: Path | str) -> list[Path]:
    root = Path(episodes_root)
    written: list[Path] = []
    if not root.is_dir():
        return written
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        if (ep / "events.jsonl").is_file():
            written.append(write_episode_narrative(ep))
    return written
