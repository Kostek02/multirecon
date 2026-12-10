"""Experiment-level stopping behaviour report."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from mrf.logging.paths import experiment_dir
from mrf.logging.schema import EVENT_EPISODE_FINISHED, EVENT_STEP_COMPLETED

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _episode_termination(ep_dir: Path) -> str | None:
    for line in (ep_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines():
        event = json.loads(line)
        if event.get("event_type") == EVENT_EPISODE_FINISHED:
            return event.get("payload", {}).get("termination_reason")
    metrics_path = ep_dir / "metrics.json"
    if metrics_path.is_file():
        return json.loads(metrics_path.read_text(encoding="utf-8")).get("stopping", {}).get(
            "termination_reason"
        )
    return None


def build_stopping_report(experiment_id: str) -> str:
    root = experiment_dir(experiment_id) / "episodes"
    counts: Counter[str] = Counter()
    termination_counts: Counter[str] = Counter()
    heuristic_rules: Counter[str] = Counter()

    if not root.is_dir():
        return f"# Stopping report — {experiment_id}\n\n(no episodes found)\n"

    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        strategy = manifest.get("strategy", "unknown")
        term = _episode_termination(ep)
        if term:
            termination_counts[f"{strategy}: {term}"] += 1

        found_stop = False
        for line in (ep / "events.jsonl").read_text(encoding="utf-8").strip().splitlines():
            event = json.loads(line)
            if event.get("event_type") != EVENT_STEP_COMPLETED:
                continue
            payload = event.get("payload", {})
            rule = payload.get("heuristic_rule")
            if rule:
                heuristic_rules[rule] += 1
            if payload.get("action", {}).get("type") != "stop":
                continue
            found_stop = True
            stop_rule = rule or payload.get("decision_trace", {}).get("rule")
            if stop_rule:
                counts[f"{strategy}: {stop_rule}"] += 1
            elif strategy == "no_recon":
                counts["no_recon: immediate stop"] += 1
            elif strategy == "q_learning":
                counts["q_learning: greedy stop"] += 1
            else:
                counts[f"{strategy}: stop"] += 1

        if not found_stop and term == "budget_exhausted":
            counts[f"{strategy}: budget exhausted (no stop action)"] += 1

    lines = [f"# Stopping report — {experiment_id}", "", "| Stop reason | Count |", "| ----------- | ----: |"]
    if counts:
        for reason, n in sorted(counts.items()):
            lines.append(f"| {reason} | {n} |")
    else:
        lines.append("| (no voluntary stops logged) | 0 |")
    lines.append("")

    if termination_counts:
        lines.extend(
            [
                "## Termination reasons (all episodes)",
                "",
                "| Strategy / reason | Count |",
                "| ----------------- | ----: |",
            ]
        )
        for reason, n in sorted(termination_counts.items()):
            lines.append(f"| {reason} | {n} |")
        lines.append("")

    if heuristic_rules:
        lines.extend(
            [
                "## Heuristic rule activation (all steps)",
                "",
                "| Rule | Activations |",
                "| ---- | ----------: |",
            ]
        )
        for rule, n in sorted(heuristic_rules.items()):
            lines.append(f"| {rule} | {n} |")
        lines.append("")
    return "\n".join(lines)


def write_stopping_report(experiment_id: str, output_dir: Path | str | None = None) -> Path:
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / experiment_id
    out.mkdir(parents=True, exist_ok=True)
    path = out / "stopping_report.md"
    path.write_text(build_stopping_report(experiment_id), encoding="utf-8")
    return path
