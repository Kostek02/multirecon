"""Export per-step episode tables for analysis (long-format CSV)."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from mrf.logging.schema import EVENT_STEP_COMPLETED

_STEP_FIELDS = (
    "scenario_id",
    "strategy",
    "episode_id",
    "seed",
    "step",
    "action_type",
    "target_subnet",
    "target_host",
    "critical_coverage",
    "service_coverage",
    "host_coverage",
    "topology_coverage",
    "reward_total",
    "budget_remaining",
    "facts_new_hosts",
    "facts_new_services",
    "facts_subnets_unlocked",
    "redundant",
    "heuristic_rule",
    "q_margin",
    "q_chosen",
)


def _action_parts(action: dict[str, Any] | None) -> tuple[str, str, str]:
    if not action:
        return "", "", ""
    return (
        str(action.get("type", "")),
        str(action.get("target_subnet") or ""),
        str(action.get("target_host") or ""),
    )


def episode_steps_rows(episode_dir: Path | str) -> list[dict[str, Any]]:
    root = Path(episode_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    events = [
        json.loads(line)
        for line in (root / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        if line.strip()
    ]
    rows: list[dict[str, Any]] = []
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = event.get("payload", {})
        action = payload.get("action") or {}
        atype, subnet, host = _action_parts(action)
        coverage = payload.get("coverage", {})
        reward = payload.get("reward", {})
        delta = payload.get("knowledge_delta", {})
        trace = payload.get("decision_trace", {})
        rows.append(
            {
                "scenario_id": manifest.get("scenario_id", ""),
                "strategy": manifest.get("strategy", ""),
                "episode_id": manifest.get("episode_id", ""),
                "seed": manifest.get("seed", ""),
                "step": event.get("step", ""),
                "action_type": atype,
                "target_subnet": subnet,
                "target_host": host,
                "critical_coverage": coverage.get("critical", ""),
                "service_coverage": coverage.get("service", ""),
                "host_coverage": coverage.get("host", ""),
                "topology_coverage": coverage.get("topology", ""),
                "reward_total": reward.get("total", ""),
                "budget_remaining": payload.get("budget_remaining", ""),
                "facts_new_hosts": len(delta.get("new_hosts", [])),
                "facts_new_services": len(delta.get("new_services", [])),
                "facts_subnets_unlocked": len(delta.get("subnets_unlocked", [])),
                "redundant": payload.get("redundant", False),
                "heuristic_rule": payload.get("heuristic_rule", ""),
                "q_margin": trace.get("margin", ""),
                "q_chosen": trace.get("chosen_q") or trace.get("q_value", ""),
            }
        )
    return rows


def write_episode_steps_csv(episode_dir: Path | str, output_path: Path | str | None = None) -> Path:
    root = Path(episode_dir)
    out = Path(output_path) if output_path else root / "steps.csv"
    rows = episode_steps_rows(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(_STEP_FIELDS))
        writer.writeheader()
        writer.writerows(rows)
    return out


def write_all_episode_steps_csv(episodes_root: Path | str) -> list[Path]:
    """Write ``steps.csv`` for every episode directory under *episodes_root*."""
    root = Path(episodes_root)
    written: list[Path] = []
    if not root.is_dir():
        return written
    for episode_dir in sorted(p for p in root.iterdir() if p.is_dir() and (p / "events.jsonl").is_file()):
        written.append(write_episode_steps_csv(episode_dir))
    return written


def append_episode_steps_csv(episode_dir: Path | str, output_path: Path | str) -> int:
    """Append one episode's steps to a combined long-format CSV. Returns rows written."""
    rows = episode_steps_rows(episode_dir)
    out = Path(output_path)
    write_header = not out.is_file()
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(_STEP_FIELDS))
        if write_header:
            writer.writeheader()
        writer.writerows(rows)
    return len(rows)
