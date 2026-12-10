"""V2 episode metrics — information gain, mission sufficiency, matched-coverage helpers."""

from __future__ import annotations

from typing import Any

from mrf.logging.schema import EVENT_STEP_COMPLETED


def apply_matched_coverage_gate(
    episodes: list[dict[str, Any]],
    *,
    threshold: float = 0.95,
    coverage_key: tuple[str, ...] = ("coverage", "critical"),
) -> list[dict[str, Any]]:
    """Filter episodes meeting minimum critical coverage for efficiency comparison."""

    def _get_nested(d: dict, path: tuple[str, ...]) -> Any:
        cur: Any = d
        for key in path:
            if not isinstance(cur, dict):
                return None
            cur = cur.get(key)
        return cur

    filtered = []
    for ep in episodes:
        cov = _get_nested(ep, coverage_key)
        if cov is not None and float(cov) >= threshold:
            filtered.append(ep)
    return filtered


def compute_information_block_v2(events: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate belief-entropy reduction from step events."""
    deltas: list[float] = []
    for ev in events:
        if ev.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = ev.get("payload", {})
        agent_belief = payload.get("agent_belief")
        if isinstance(agent_belief, dict) and "entropy_delta" in agent_belief:
            deltas.append(float(agent_belief["entropy_delta"]))
    total = sum(d for d in deltas if d > 0)
    return {
        "total_info_gain": round(total, 6),
        "info_gain_per_step_mean": round(total / max(len(deltas), 1), 6),
        "steps_with_info_gain": sum(1 for d in deltas if d > 0),
    }


def compute_stopping_block_v2(
    events: list[dict[str, Any]],
    *,
    mission_threshold: float = 0.85,
) -> dict[str, Any]:
    """Stopping quality from agent belief (V2)."""
    sufficiency_step: int | None = None
    stop_step: int | None = None
    marginal_voi = 0.0
    belief_entropy_at_stop = 0.0
    for ev in events:
        if ev.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = ev.get("payload", {})
        step_idx = int(ev.get("step", 0))
        agent_belief = payload.get("agent_belief") or {}
        if not isinstance(agent_belief, dict):
            continue
        mission_p = float(agent_belief.get("mission_probability", 0.0))
        if sufficiency_step is None and mission_p >= mission_threshold:
            sufficiency_step = step_idx
        action = payload.get("action") or {}
        if action.get("type") == "stop":
            stop_step = step_idx
            marginal_voi = float(payload.get("marginal_voi", 0.0) or 0.0)
            belief_entropy_at_stop = float(agent_belief.get("entropy", 0.0))
    steps_after_sufficiency = 0
    if sufficiency_step is not None and stop_step is not None:
        steps_after_sufficiency = max(stop_step - sufficiency_step, 0)
    return {
        "steps_after_sufficiency": steps_after_sufficiency,
        "marginal_voi_at_stop": marginal_voi,
        "belief_entropy_at_stop": belief_entropy_at_stop,
        "mission_sufficiency_step": sufficiency_step,
    }
