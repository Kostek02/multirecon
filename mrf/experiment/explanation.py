"""Research-readable episode explanation briefs (causal synthesis)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.benchmark.oracle import oracle_actions_for_scenario
from mrf.config import load_scenario_by_id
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


def describe_episode_explanation(episode_dir: Path | str) -> str:
    root = Path(episode_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    events = [
        json.loads(line)
        for line in (root / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]
    steps = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    finished = next((e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED), None)

    strategy = manifest.get("strategy", "?")
    strategy_display = strategy
    if strategy == "human":
        strategy_display = "oracle (scripted validator path)"
    scenario_id = manifest.get("scenario_id", "?")
    critical_step: int | None = None
    plateau_steps: list[int] = []
    stop_reason = "—"

    for event in steps:
        step = int(event.get("step", 0))
        payload = event.get("payload", {})
        if payload.get("coverage", {}).get("critical", 0) >= 1.0 and critical_step is None:
            critical_step = step
        if payload.get("information_plateau"):
            plateau_steps.append(step)
        if payload.get("action", {}).get("type") == "stop":
            trace = payload.get("decision_trace", {})
            stop_reason = trace.get("stop_rationale") or trace.get("rule") or trace.get("baseline_rationale") or "stop"
            if payload.get("heuristic_rule"):
                stop_reason = f"heuristic {payload['heuristic_rule']}: {stop_reason}"
            if payload.get("stopping_context"):
                sac = payload["stopping_context"].get("coverage_at_stop", {})
                stop_reason += f" (service={sac.get('service', 0):.2f} at stop)"

    if stop_reason == "—" and finished:
        term = finished.get("payload", {}).get("termination_reason")
        if term == "budget_exhausted":
            stop_reason = (
                "Budget exhausted (no voluntary stop). "
                "See regret_vs_oracle_steps in metrics.json for over-reconnaissance."
            )
        elif term:
            stop_reason = str(term)

    lines = [
        f"# Episode explanation: {manifest.get('episode_id')}",
        "",
        f"- **Strategy:** {strategy_display}",
        f"- **Scenario:** {scenario_id}",
        f"- **Backend:** {manifest.get('backend_mode')}",
        "",
        "## Summary",
        "",
    ]

    if finished:
        fp = finished.get("payload", {})
        fc = fp.get("final_coverage", {})
        lines.append(
            f"Episode ended after {fp.get('step_count')} steps "
            f"(critical={fc.get('critical', 0):.2f}, service={fc.get('service', 0):.2f}, "
            f"reason={fp.get('termination_reason')})."
        )
    if critical_step is not None:
        lines.append(f"Critical asset first reached at step {critical_step}.")
    else:
        lines.append("Critical asset was **not** discovered.")

    lines.extend(["", "## Stopping", "", stop_reason, ""])

    if plateau_steps:
        lines.append(f"Information plateau steps (zero new facts on scan): {plateau_steps}")
        lines.append("")

    lines.extend(["## Decision highlights", ""])
    for event in steps:
        payload = event.get("payload", {})
        trace = payload.get("decision_trace", {})
        action_str = _format_action(payload.get("action"))
        highlight = trace.get("rule") or trace.get("margin")
        if trace.get("strategy") == "q_learning":
            ru = trace.get("runner_up_action") or trace.get("runner_up_q")
            highlight = f"Q margin={trace.get('margin')} runner_up={ru}"
        if trace.get("display_name") == "oracle":
            highlight = f"oracle step {trace.get('oracle_step_index')}"
        lines.append(f"- Step {event.get('step')}: {action_str} — {highlight or '—'}")

    try:
        scenario = load_scenario_by_id(scenario_id)
        from mrf.benchmark.oracle_derive import derive_oracle_path

        oracle_steps = derive_oracle_path(scenario)
        oracle = oracle_actions_for_scenario(scenario)
        diverged = None
        diverged_rationale = None
        for i, (event, oracle_action) in enumerate(zip(steps, oracle, strict=False)):
            act = event.get("payload", {}).get("action", {})
            if (act.get("type"), act.get("target_subnet"), act.get("target_host")) != (
                oracle_action.get("type"),
                oracle_action.get("target_subnet"),
                oracle_action.get("target_host"),
            ):
                diverged = i + 1
                if i < len(oracle_steps):
                    diverged_rationale = oracle_steps[i].rationale or oracle_steps[i].stop_justification
                break
        if diverged:
            lines.extend(["", "## Oracle divergence", "", f"First divergence from validator oracle at step {diverged}."])
            if diverged_rationale:
                lines.append(f"Oracle expected: {diverged_rationale}")
    except (FileNotFoundError, ValueError, KeyError):
        pass

    metrics_path = root / "metrics.json"
    if metrics_path.is_file():
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        stopping = metrics.get("stopping", {})
        regret = stopping.get("regret_vs_oracle_steps")
        if regret is not None:
            lines.extend(["", "## Metrics", "", f"- Regret vs oracle: **{regret}** steps"])
        downstream = metrics.get("downstream_utility", {})
        if "success" in downstream:
            lines.append(f"- Exploitation success: **{downstream['success']}**")
        recon = metrics.get("recon", {})
        if recon.get("oracle_alignment_score") is not None:
            lines.append(f"- Oracle alignment score: **{recon['oracle_alignment_score']}**")

    lines.append("")
    return "\n".join(lines)


def describe_q_learning_postmortem(episode_dir: Path | str) -> str:
    """Per-step Q-value audit for Q-learning episodes."""
    root = Path(episode_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("strategy") != "q_learning":
        return ""
    events = [
        json.loads(line)
        for line in (root / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]
    steps = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    lines = [
        f"# Q-learning postmortem: {manifest.get('episode_id')}",
        "",
        "| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |",
        "| ---- | ------ | -------: | --------- | -----: | -------------------- |",
    ]
    scenario_id = manifest.get("scenario_id", "?")
    oracle_actions: list[dict[str, Any]] = []
    try:
        scenario = load_scenario_by_id(scenario_id)
        oracle_actions = oracle_actions_for_scenario(scenario)
    except (FileNotFoundError, ValueError, KeyError):
        pass

    first_suboptimal: int | None = None
    for i, event in enumerate(steps):
        payload = event.get("payload", {})
        trace = payload.get("decision_trace", {})
        action = _format_action(payload.get("action"))
        q_chosen = trace.get("greedy_q") or trace.get("chosen_q") or trace.get("q_value")
        runner = trace.get("runner_up_action") or trace.get("runner_up_q") or "—"
        margin = trace.get("margin", "—")
        subopt = "—"
        if i < len(oracle_actions):
            act = payload.get("action", {})
            oa = oracle_actions[i]
            if (act.get("type"), act.get("target_subnet"), act.get("target_host")) != (
                oa.get("type"),
                oa.get("target_subnet"),
                oa.get("target_host"),
            ):
                subopt = "yes"
                if first_suboptimal is None:
                    first_suboptimal = int(event.get("step", i + 1))
        lines.append(f"| {event.get('step')} | `{action}` | {q_chosen} | {runner} | {margin} | {subopt} |")

    if first_suboptimal is not None:
        lines.extend(["", f"First suboptimal action vs oracle at step {first_suboptimal}.", ""])
    else:
        lines.extend(["", "All logged steps match oracle action sequence (or oracle unavailable).", ""])
    return "\n".join(lines)


def describe_dqn_postmortem(episode_dir: Path | str) -> str:
    """Per-step Q-value audit for DQN episodes."""
    root = Path(episode_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("strategy") != "dqn":
        return ""
    events = [
        json.loads(line)
        for line in (root / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]
    steps = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    encoder = manifest.get("observation_encoder") or manifest.get("annotations", {}).get("observation_encoder", "?")
    lines = [
        f"# DQN postmortem: {manifest.get('episode_id')}",
        "",
        f"Observation encoder: `{encoder}`",
        "",
        "| Step | Action | Q chosen | Runner-up | Margin |",
        "| ---- | ------ | -------: | --------- | -----: |",
    ]
    for event in steps:
        payload = event.get("payload", {})
        trace = payload.get("decision_trace", {})
        action = _format_action(payload.get("action"))
        q_chosen = trace.get("greedy_q", "—")
        runner = trace.get("runner_up_q", "—")
        margin = trace.get("margin", "—")
        lines.append(f"| {event.get('step')} | `{action}` | {q_chosen} | {runner} | {margin} |")
    lines.append("")
    return "\n".join(lines)


def write_episode_explanation(episode_dir: Path | str) -> Path:
    root = Path(episode_dir)
    out = root / "episode_explanation.md"
    out.write_text(describe_episode_explanation(root), encoding="utf-8")
    postmortem = describe_q_learning_postmortem(root)
    if postmortem:
        (root / "q_learning_postmortem.md").write_text(postmortem, encoding="utf-8")
    dqn_post = describe_dqn_postmortem(root)
    if dqn_post:
        (root / "dqn_postmortem.md").write_text(dqn_post, encoding="utf-8")
    return out


def write_all_episode_explanations(episodes_root: Path | str) -> list[Path]:
    root = Path(episodes_root)
    written: list[Path] = []
    if not root.is_dir():
        return written
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        if (ep / "events.jsonl").is_file():
            written.append(write_episode_explanation(ep))
    return written
