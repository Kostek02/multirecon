"""Decision timeline markdown from episode logs."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.logging.schema import EVENT_STEP_COMPLETED


def describe_decision_timeline(episode_dir: Path) -> str:
    manifest = json.loads((episode_dir / "manifest.json").read_text(encoding="utf-8"))
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        if line.strip()
    ]
    lines = [
        f"# Decision timeline — {manifest.get('episode_id', episode_dir.name)}",
        "",
        f"Strategy: **{manifest.get('strategy')}** | Scenario: **{manifest.get('scenario_id')}** | Seed: {manifest.get('seed')}",
        "",
    ]
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        step = event.get("step")
        payload = event.get("payload", {})
        action = payload.get("action", {})
        atype = action.get("type", "?")
        target = action.get("target_subnet") or action.get("target_host") or ""
        reward = payload.get("reward", {})
        total = reward.get("total") if isinstance(reward, dict) else reward
        cov = payload.get("coverage", {})
        critical = cov.get("critical", cov.get("critical_coverage", "—"))
        trace = payload.get("decision_trace", {})
        rationale = trace.get("selected_rationale") or payload.get("heuristic_rule") or payload.get("stop_reason") or ""
        lines.append(f"## Step {step}")
        lines.append(f"- **Action:** `{atype}` {target}")
        lines.append(f"- **Reward:** {total}")
        lines.append(f"- **Critical coverage:** {critical}")
        if rationale:
            lines.append(f"- **Rationale:** {rationale}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_decision_timeline(episode_dir: Path) -> Path:
    out = episode_dir / "decision_timeline.md"
    out.write_text(describe_decision_timeline(episode_dir), encoding="utf-8")
    return out


def write_all_decision_timelines(episodes_dir: Path) -> list[Path]:
    paths: list[Path] = []
    if not episodes_dir.is_dir():
        return paths
    for ep in sorted(p for p in episodes_dir.iterdir() if p.is_dir()):
        if (ep / "events.jsonl").is_file():
            paths.append(write_decision_timeline(ep))
    return paths
