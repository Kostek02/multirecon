"""Event schema v1.2 — JSONL envelope and StepCompleted payload contract."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

# StepCompleted payload fields (written by EpisodeLogger.log_step):
#   action, valid, blocked, invalid, error, action_cost
#   knowledge_delta (new_hosts, new_services, subnets_unlocked)
#   step_outcome (coverage_delta, facts_gained) — schema 1.2
#   cumulative (host_count, discovered_host_ids, scan_count, pivot_count, ...)
#   coverage (host, service, critical fractions)
#   reward (information, cost, redundancy, pivot, total)
#   decision_context (valid_actions, coverage_before)
#   stopping_context (coverage_at_stop, steps_after_critical) — STOP steps only
#   scan (xml_path, fixture_id, backend_mode, scan_execution) — when scan ran
#   observation_vector — optional (schema 1.3, RCA runs only via log_annotations)
#
# Intentionally excluded by default: observation vector, full knowledge state snapshot.

SCHEMA_VERSION = "2.0"
SCHEMA_VERSION_RCA = "2.0"

EVENT_EPISODE_STARTED = "EpisodeStarted"
EVENT_STEP_COMPLETED = "StepCompleted"
EVENT_EPISODE_FINISHED = "EpisodeFinished"

EVENT_TYPES = frozenset(
    {
        EVENT_EPISODE_STARTED,
        EVENT_STEP_COMPLETED,
        EVENT_EPISODE_FINISHED,
    }
)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def build_event(
    *,
    event_type: str,
    event_id: int,
    episode_id: str,
    step: int,
    scenario_id: str,
    backend_mode: str,
    payload: dict[str, Any],
    strategy: str | None = None,
    experiment_id: str | None = None,
    run_context: str = "episode",
    annotations: dict[str, Any] | None = None,
    timestamp: str | None = None,
) -> dict[str, Any]:
    """Build a single JSONL event record."""
    if event_type not in EVENT_TYPES:
        raise ValueError(f"unknown event_type: {event_type}")

    return {
        "schema_version": SCHEMA_VERSION,
        "event_type": event_type,
        "event_id": event_id,
        "timestamp": timestamp or utc_now_iso(),
        "episode_id": episode_id,
        "experiment_id": experiment_id,
        "step": step,
        "strategy": strategy,
        "scenario_id": scenario_id,
        "backend_mode": backend_mode,
        "run_context": run_context,
        "annotations": annotations or {},
        "payload": payload,
    }
