"""Behaviour-centric analysis over episode logs (v2 research phase)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from mrf.logging.paths import experiment_dir


def action_sequence_from_events(events: list[dict[str, Any]]) -> list[str]:
    """Ordered action keys from StepCompleted events."""
    seq: list[str] = []
    for event in events:
        if event.get("event_type") != "StepCompleted":
            continue
        action = event.get("payload", {}).get("action", {})
        seq.append(
            f"{action.get('type')}:{action.get('target_subnet')}:{action.get('target_host')}"
        )
    return seq


def behaviour_fingerprint(events: list[dict[str, Any]]) -> str:
    """Hash of action sequence for clustering."""
    seq = "|".join(action_sequence_from_events(events))
    return hashlib.sha256(seq.encode()).hexdigest()[:16]


def load_episode_events(experiment_id: str, episode_id: str) -> list[dict[str, Any]]:
    path = experiment_dir(experiment_id) / "episodes" / episode_id / "events.jsonl"
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def trajectory_distance(seq_a: list[str], seq_b: list[str]) -> float:
    """Normalised Levenshtein distance between action sequences."""
    if not seq_a and not seq_b:
        return 0.0
    if not seq_a or not seq_b:
        return 1.0
    m, n = len(seq_a), len(seq_b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if seq_a[i - 1] == seq_b[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
    return round(dp[m][n] / max(m, n), 4)


def analyse_experiment_behaviour(experiment_id: str) -> dict[str, Any]:
    """Per-episode behavioural fingerprints and within-strategy trajectory spread."""
    root = experiment_dir(experiment_id) / "episodes"
    if not root.is_dir():
        raise FileNotFoundError(root)

    by_strategy: dict[str, list[dict[str, Any]]] = {}
    for ep_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        events_path = ep_dir / "events.jsonl"
        metrics_path = ep_dir / "metrics.json"
        if not events_path.is_file():
            continue
        events = [json.loads(line) for line in events_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        strategy = "unknown"
        if metrics_path.is_file():
            strategy = json.loads(metrics_path.read_text(encoding="utf-8")).get("strategy", "unknown")
        seq = action_sequence_from_events(events)
        entry = {
            "episode_id": ep_dir.name,
            "fingerprint": behaviour_fingerprint(events),
            "action_sequence": seq,
            "length": len(seq),
        }
        by_strategy.setdefault(strategy, []).append(entry)

    spread: dict[str, float] = {}
    for strategy, entries in by_strategy.items():
        if len(entries) < 2:
            spread[strategy] = 0.0
            continue
        distances = []
        for i in range(len(entries)):
            for j in range(i + 1, len(entries)):
                distances.append(trajectory_distance(entries[i]["action_sequence"], entries[j]["action_sequence"]))
        spread[strategy] = round(sum(distances) / len(distances), 4) if distances else 0.0

    return {
        "experiment_id": experiment_id,
        "strategies": by_strategy,
        "mean_trajectory_distance": spread,
    }


FAILURE_MODES = {
    "over_reconnaissance": "steps_after_critical > 2 with budget exhaustion",
    "wrong_pivot": "pivot into trap subnet before critical discovery",
    "premature_stop": "stop before critical_coverage >= 1.0",
    "scan_redundancy": "redundancy_rate > 0.3",
    "deception_susceptible": "false positive host acted upon",
    "observation_aliasing": "identical observation, divergent optimal action",
}
