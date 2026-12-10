"""Human-readable episode summaries from frozen ``events.jsonl`` logs."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.evaluation.metrics import load_episode_events
from mrf.logging.schema import EVENT_EPISODE_FINISHED, EVENT_STEP_COMPLETED


def _format_action(action: dict | None) -> str:
    if not action:
        return "—"
    atype = action.get("type", "?")
    if atype == "stop":
        return "stop"
    if atype == "pivot":
        return f"pivot({action.get('target_host')})"
    return f"{atype}({action.get('target_subnet')})"


def _knowledge_delta_summary(delta: dict) -> str:
    parts: list[str] = []
    if delta.get("new_hosts"):
        parts.append(f"+{len(delta['new_hosts'])}h")
    if delta.get("new_services"):
        parts.append(f"+{len(delta['new_services'])}s")
    if delta.get("subnets_unlocked"):
        parts.append(f"+{len(delta['subnets_unlocked'])}net")
    return ",".join(parts) if parts else "—"


def describe_episode(episode_dir: Path | str, *, verbose: bool = False) -> str:
    """Return a terminal-friendly step table for one episode directory."""
    root = Path(episode_dir)
    manifest, events = load_episode_events(root)

    critical_step: int | None = None
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        if event.get("payload", {}).get("coverage", {}).get("critical", 0) >= 1.0:
            critical_step = int(event["step"])
            break

    lines = [
        f"Episode: {manifest.get('episode_id')}  strategy={manifest.get('strategy')}  "
        f"seed={manifest.get('seed')}  backend={manifest.get('backend_mode')}",
    ]
    annotations = manifest.get("annotations") or {}
    if annotations.get("human_mode"):
        lines.append(f"human_mode: {annotations['human_mode']}")
    lines.extend([
        f"Scenario: {manifest.get('scenario_id')}  sha256={manifest.get('scenario_sha256', '')[:12]}…",
        "",
        f"{'Step':>4}  {'Action':<24}  {'ΔKnow':>6}  {'Hosts':>5}  {'Svc':>5}  "
        f"{'Crit':>5}  {'Reward':>7}  {'Budget':>6}",
        "-" * 82,
    ])

    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        step = int(event.get("step", 0))
        payload = event.get("payload", {})
        action = _format_action(payload.get("action"))
        coverage = payload.get("coverage", {})
        reward = payload.get("reward", {})
        delta = _knowledge_delta_summary(payload.get("knowledge_delta", {}))
        stop_marker = " *crit*" if step == critical_step else ""
        lines.append(
            f"{step:4d}  {action:<24}  {delta:>6}  {coverage.get('host', 0):5.2f}  "
            f"{coverage.get('service', 0):5.2f}  {coverage.get('critical', 0):5.2f}  "
            f"{reward.get('total', 0):7.1f}  {payload.get('budget_remaining', 0):6d}{stop_marker}"
        )
        if verbose:
            ctx = payload.get("decision_context", {})
            lines.append(f"      valid_actions={ctx.get('valid_action_count', 0)}")
            outcome = payload.get("step_outcome", {})
            if outcome:
                cd = outcome.get("coverage_delta", {})
                lines.append(
                    f"      step_outcome: Δcrit={cd.get('critical', 0):.2f} facts={outcome.get('facts_gained', 0)}"
                )
            if payload.get("heuristic_rule"):
                lines.append(f"      heuristic_rule={payload['heuristic_rule']}")
            stop_ctx = payload.get("stopping_context")
            if stop_ctx:
                sac = stop_ctx.get("coverage_at_stop", {})
                lines.append(
                    f"      stopping: crit={sac.get('critical', 0):.2f} "
                    f"steps_after_critical={stop_ctx.get('steps_after_critical')}"
                )
            ql = payload.get("q_learning_context")
            if ql:
                lines.append(
                    f"      q_learning: Q={ql.get('greedy_q')} margin={ql.get('margin')}"
                )
            scan = payload.get("scan") or {}
            if scan.get("scan_duration_ms") is not None:
                lines.append(f"      scan_duration_ms={scan['scan_duration_ms']}")

    finished = next((e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED), None)
    if finished:
        fp = finished.get("payload", {})
        fc = fp.get("final_coverage", {})
        lines.append("")
        lines.append(
            f"Finished: {fp.get('step_count')} steps, critical={fc.get('critical', 0):.2f}, "
            f"service={fc.get('service', 0):.2f}, reason={fp.get('termination_reason')}"
        )
        if critical_step is not None:
            lines.append(f"Critical discovered at step {critical_step}")

    return "\n".join(lines)


def print_episode_summary(episode_dir: Path | str, *, verbose: bool = False) -> None:
    print(describe_episode(episode_dir, verbose=verbose))
