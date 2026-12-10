"""Derive per-episode and experiment metrics from ``events.jsonl`` (source of truth).

``metrics.json`` and ``summary.json`` are recomputable via ``recompute_experiment_metrics``.
"""

from __future__ import annotations

import csv
import json
import statistics
from pathlib import Path
from typing import Any

from mrf.config import load_scenario
from mrf.evaluation.exploitation import evaluate_exploitation
from mrf.logging.paths import experiment_dir
from mrf.logging.schema import EVENT_EPISODE_FINISHED, EVENT_STEP_COMPLETED

METRICS_SCHEMA_VERSION = "1.3"
_REPO_ROOT = Path(__file__).resolve().parents[2]


def load_episode_events(episode_dir: Path | str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Load manifest and parsed events from an episode directory."""
    root = Path(episode_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    lines = (root / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    events = [json.loads(line) for line in lines if line.strip()]
    return manifest, events


def _scenario_from_manifest(manifest: dict[str, Any]):
    scenario_path = manifest.get("scenario_path", "scenarios/tiny_office/scenario.yaml")
    path = Path(scenario_path)
    if not path.is_absolute():
        path = _REPO_ROOT / path
    return load_scenario(path)


def compute_efficiency(events: list[dict[str, Any]]) -> dict[str, Any]:
    """Information efficiency proxies from step deltas."""
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    valid_steps = [e for e in step_events if e.get("payload", {}).get("valid")]
    scan_steps = [e for e in valid_steps if e.get("payload", {}).get("scan")]

    new_facts = 0
    for event in valid_steps:
        delta = event.get("payload", {}).get("knowledge_delta", {})
        new_facts += len(delta.get("new_hosts", []))
        new_facts += len(delta.get("new_services", []))
        new_facts += len(delta.get("subnets_unlocked", []))

    action_count = len(valid_steps)
    scan_count = len(scan_steps)
    return {
        "new_facts_total": new_facts,
        "facts_per_action": round(new_facts / action_count, 4) if action_count else 0.0,
        "facts_per_scan": round(new_facts / scan_count, 4) if scan_count else 0.0,
    }


def _total_action_cost(events: list[dict[str, Any]]) -> int:
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    return sum(int(e.get("payload", {}).get("action_cost", 0) or 0) for e in step_events)


def _scan_diversity(events: list[dict[str, Any]]) -> int:
    """Count unique (subnet, scan_action_type) pairs across valid scan steps."""
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    pairs: set[tuple[str, str]] = set()
    for event in step_events:
        payload = event.get("payload", {})
        if not payload.get("valid") or not payload.get("scan"):
            continue
        action = payload.get("action", {})
        action_type = action.get("type", "")
        if action_type not in ("host_discovery", "service_scan", "subnet_discovery"):
            continue
        subnet = action.get("target_subnet") or action.get("target_host") or ""
        pairs.add((subnet, action_type))
    return len(pairs)


def _over_reconnaissance_steps(events: list[dict[str, Any]]) -> int | None:
    """Steps after full critical and service coverage were first reached."""
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    complete_step: int | None = None
    for event in step_events:
        coverage = event.get("payload", {}).get("coverage", {})
        if coverage.get("critical", 0) >= 1.0 and coverage.get("service", 0) >= 1.0:
            complete_step = int(event["step"])
            break
    if complete_step is None:
        return None
    finished = next(e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED)
    step_count = int(finished.get("payload", {}).get("step_count", 0))
    return max(step_count - complete_step, 0)


def _rl_context_from_step(payload: dict[str, Any]) -> dict[str, Any]:
    return payload.get("q_learning_context") or payload.get("dqn_context") or {}


def _rl_aggregates(events: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Episode-level RL diagnostics from per-step q_learning_context or dqn_context."""
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    margins: list[float] = []
    value_estimates: list[float] = []
    unseen_steps = 0
    for event in step_events:
        payload = event.get("payload", {})
        rl_ctx = _rl_context_from_step(payload)
        if not rl_ctx:
            continue
        margin = rl_ctx.get("margin")
        if margin is not None:
            margins.append(float(margin))
        value = rl_ctx.get("value_estimate")
        if value is None:
            value = rl_ctx.get("greedy_q")
        if value is not None:
            value_estimates.append(float(value))
        if rl_ctx.get("unseen_state"):
            unseen_steps += 1
    if not margins and unseen_steps == 0 and not value_estimates:
        return None
    valid_count = len([e for e in step_events if e.get("payload", {}).get("valid")])
    block: dict[str, Any] = {
        "mean_q_margin": round(statistics.mean(margins), 4) if margins else None,
        "unseen_state_steps": unseen_steps,
        "unseen_state_rate": round(unseen_steps / valid_count, 4) if valid_count else 0.0,
    }
    if value_estimates:
        block["mean_value_estimate"] = round(statistics.mean(value_estimates), 4)
    return block


def _regret_vs_oracle(step_count: int | None, scenario) -> int | None:
    benchmark = scenario.benchmark
    if benchmark is None or benchmark.expected_episode_length is None:
        return None
    optimal = benchmark.expected_episode_length.optimal_actions
    if step_count is None or optimal is None:
        return None
    return max(int(step_count) - int(optimal), 0)


def _redundancy_rate(events: list[dict[str, Any]]) -> float:
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    valid = [e for e in step_events if e.get("payload", {}).get("valid")]
    if not valid:
        return 0.0
    redundant = sum(1 for e in valid if e.get("payload", {}).get("redundant"))
    return round(redundant / len(valid), 4)


def _last_budget(events: list[dict[str, Any]]) -> int | None:
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    if not step_events:
        return None
    return step_events[-1].get("payload", {}).get("budget_remaining")


def _last_mission_probability(events: list[dict[str, Any]]) -> float | None:
    """Final agent mission probability from V2 step logs."""
    for event in reversed(events):
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        agent_belief = event.get("payload", {}).get("agent_belief")
        if isinstance(agent_belief, dict) and "mission_probability" in agent_belief:
            return float(agent_belief["mission_probability"])
    return None


def _first_pivot_step(events: list[dict[str, Any]]) -> int | None:
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        if event.get("payload", {}).get("action", {}).get("type") == "pivot":
            return int(event["step"])
    return None


def _oracle_alignment_score(step_count: int | None, regret: int | None) -> float | None:
    if step_count is None or regret is None or step_count <= 0:
        return None
    return round(max(0.0, 1.0 - regret / step_count), 4)


def _action_key(action: dict[str, Any] | None) -> tuple[str, str | None, str | None]:
    if not action:
        return ("?", None, None)
    return (action.get("type", "?"), action.get("target_subnet"), action.get("target_host"))


def _shannon_entropy(counts: dict[str, int]) -> float:
    total = sum(counts.values())
    if total <= 0:
        return 0.0
    import math

    entropy = 0.0
    for count in counts.values():
        if count > 0:
            p = count / total
            entropy -= p * math.log2(p)
    return round(entropy, 4)


def compute_information_metrics(events: list[dict[str, Any]], stopping_quality: dict[str, Any]) -> dict[str, Any]:
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    valid_steps = [e for e in step_events if e.get("payload", {}).get("valid")]

    marginal_facts: list[int] = []
    last_info_step: int | None = None
    critical_step = stopping_quality.get("critical_discovery_step")
    coverage_velocity: float | None = None

    for event in valid_steps:
        payload = event.get("payload", {})
        delta = payload.get("knowledge_delta", {})
        step_facts = (
            len(delta.get("new_hosts", []))
            + len(delta.get("new_services", []))
            + len(delta.get("subnets_unlocked", []))
        )
        marginal_facts.append(step_facts)
        if step_facts > 0:
            last_info_step = int(event["step"])

    if critical_step and critical_step > 0:
        coverage_velocity = round(1.0 / critical_step, 4)

    cumulative = sum(marginal_facts)
    return {
        "cumulative_information_gain": cumulative,
        "marginal_facts_per_action_mean": round(statistics.mean(marginal_facts), 4) if marginal_facts else 0.0,
        "time_to_last_new_information": last_info_step,
        "coverage_velocity": coverage_velocity,
    }


def compute_extended_efficiency(events: list[dict[str, Any]], scenario, efficiency: dict[str, Any]) -> dict[str, Any]:
    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    valid_steps = [e for e in step_events if e.get("payload", {}).get("valid")]
    scan_steps = [e for e in valid_steps if e.get("payload", {}).get("scan")]
    pivot_steps = [
        e for e in valid_steps if e.get("payload", {}).get("action", {}).get("type") == "pivot"
    ]

    scan_facts = 0
    for event in scan_steps:
        delta = event.get("payload", {}).get("knowledge_delta", {})
        scan_facts += len(delta.get("new_hosts", [])) + len(delta.get("new_services", []))
        scan_facts += len(delta.get("subnets_unlocked", []))

    pivot_unlocks = sum(
        len(event.get("payload", {}).get("knowledge_delta", {}).get("subnets_unlocked", []))
        for event in pivot_steps
    )
    total_cost = _total_action_cost(events)
    budget = scenario.action_budget

    return {
        "scan_efficiency": round(scan_facts / len(scan_steps), 4) if scan_steps else 0.0,
        "pivot_efficiency": round(pivot_unlocks / len(pivot_steps), 4) if pivot_steps else 0.0,
        "budget_utilisation": round(total_cost / budget, 4) if budget else 0.0,
    }


def compute_behaviour_metrics(events: list[dict[str, Any]], scenario) -> dict[str, Any]:
    from mrf.benchmark.oracle import oracle_actions_for_scenario

    step_events = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    valid_steps = [e for e in step_events if e.get("payload", {}).get("valid")]

    action_counts: dict[str, int] = {}
    scan_action_counts: dict[str, int] = {}
    redundant_scans = 0
    scan_total = 0
    plateau_steps = 0
    oracle_matches = 0
    divergences = 0
    stopping_confidence: float | None = None

    try:
        oracle_actions = oracle_actions_for_scenario(scenario)
    except (FileNotFoundError, ValueError, KeyError):
        oracle_actions = []

    for i, event in enumerate(valid_steps):
        payload = event.get("payload", {})
        action = payload.get("action", {})
        atype = action.get("type", "?")
        action_counts[atype] = action_counts.get(atype, 0) + 1
        if payload.get("scan"):
            scan_total += 1
            scan_action_counts[atype] = scan_action_counts.get(atype, 0) + 1
            if payload.get("redundant"):
                redundant_scans += 1
        if payload.get("information_plateau"):
            plateau_steps += 1
        if i < len(oracle_actions):
            if _action_key(action) == _action_key(oracle_actions[i]):
                oracle_matches += 1
            else:
                divergences += 1
        if atype == "stop":
            trace = payload.get("decision_trace", {})
            ql = payload.get("q_learning_context") or {}
            margin = trace.get("margin") or ql.get("margin")
            if margin is not None:
                stopping_confidence = float(margin)

    n_valid = len(valid_steps) or 1
    return {
        "action_entropy": _shannon_entropy(action_counts),
        "scan_action_entropy": _shannon_entropy(scan_action_counts),
        "redundant_scan_rate": round(redundant_scans / scan_total, 4) if scan_total else 0.0,
        "plateau_duration": plateau_steps,
        "oracle_step_match_rate": round(oracle_matches / n_valid, 4),
        "policy_divergence_rate": round(divergences / n_valid, 4),
        "stopping_confidence": stopping_confidence,
    }


def _marginal_value_post_critical(events: list[dict[str, Any]], critical_step: int | None) -> int:
    if critical_step is None:
        return 0
    total = 0
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        if int(event["step"]) <= critical_step:
            continue
        delta = event.get("payload", {}).get("knowledge_delta", {})
        total += len(delta.get("new_hosts", [])) + len(delta.get("new_services", []))
        total += len(delta.get("subnets_unlocked", []))
    return total


def _reward_decomposition(events: list[dict[str, Any]]) -> dict[str, Any]:
    """Cumulative reward components over the episode."""
    totals = {"information": 0.0, "cost": 0.0, "redundancy": 0.0, "pivot": 0.0, "total": 0.0}
    series: list[dict[str, float]] = []
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        reward = event.get("payload", {}).get("reward") or {}
        if not reward:
            continue
        for key in ("information", "cost", "redundancy", "pivot", "total"):
            val = float(reward.get(key, 0.0))
            if key != "total":
                totals[key] += val
            else:
                totals["total"] = float(reward.get("cumulative", reward.get("total", totals["total"] + val)))
        series.append({k: float(reward.get(k, 0.0)) for k in ("information", "cost", "redundancy", "pivot", "total")})
    return {"cumulative": totals, "per_step": series}


def _scan_quality(events: list[dict[str, Any]], scenario) -> dict[str, Any]:
    """False positive / false negative / redundant scan tallies."""
    fp = fn = redundant = scans = 0
    known_ips = set(scenario.hosts_by_ip.keys())
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = event.get("payload", {})
        if not payload.get("scan"):
            continue
        scans += 1
        if payload.get("redundant"):
            redundant += 1
        scan_meta = payload.get("scan") or {}
        fp += int(scan_meta.get("false_positives_injected") or 0)
        suppressed = int(scan_meta.get("detections_suppressed") or 0)
        if suppressed:
            fn += suppressed
        phantom = int(payload.get("phantom_hosts_filtered") or 0)
        fp += phantom
    return {
        "scan_count": scans,
        "false_positives": fp,
        "false_negatives": fn,
        "redundant_scans": redundant,
        "known_host_count": len(known_ips),
    }


def compute_idrf_metrics(events: list[dict[str, Any]]) -> dict[str, Any] | None:
    """IDRF metrics: unlock sequencing and knowledge object acquisition."""
    knowledge_objects: set[str] = set()
    unlock_ids: set[str] = set()
    unlock_latency: int | None = None

    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = event.get("payload", {})
        step_ko = payload.get("knowledge_objects_revealed") or []
        step_unlocks = payload.get("information_unlocks_fired") or []
        if not step_ko and not step_unlocks:
            continue
        for obj_id in step_ko:
            knowledge_objects.add(str(obj_id))
        for unlock_id in step_unlocks:
            if str(unlock_id) not in unlock_ids and unlock_latency is None:
                unlock_latency = int(event["step"])
            unlock_ids.add(str(unlock_id))

    finished = next((e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED), None)
    step_count: int | None = None
    if finished is not None:
        fp = finished.get("payload", {})
        step_count = int(fp.get("step_count", 0) or 0)
        for obj_id in fp.get("knowledge_objects_revealed") or []:
            knowledge_objects.add(str(obj_id))
        for unlock_id in fp.get("information_unlocks_fired") or []:
            unlock_ids.add(str(unlock_id))
        if fp.get("knowledge_object_count") is not None and not knowledge_objects:
            # Fallback when step logs predate IDRF fields.
            pass

    if not knowledge_objects and not unlock_ids:
        return None

    if step_count is None:
        step_count = 0
    unlock_count = len(unlock_ids)
    return {
        "knowledge_objects_revealed": len(knowledge_objects),
        "information_unlocks_fired": unlock_count,
        "unlock_latency": unlock_latency,
        "unlock_efficiency": round(unlock_count / max(step_count, 1), 4),
    }


def compute_stopping_quality(events: list[dict[str, Any]], scenario) -> dict[str, Any]:
    """Stopping quality metrics from coverage progression."""
    finished = next(e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED)
    fp = finished.get("payload", {})
    final_coverage = fp.get("final_coverage", {})
    step_count = int(fp.get("step_count", 0))

    critical_step: int | None = None
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        coverage = event.get("payload", {}).get("coverage", {})
        if coverage.get("critical", 0) >= 1.0:
            critical_step = int(event["step"])
            break

    gt_critical = set(scenario.ground_truth.get("critical_hosts", []))
    discovered = set(fp.get("discovered_host_ids", []))
    critical_found = len(discovered & gt_critical)
    critical_total = len(gt_critical) if gt_critical else 1
    under_recon = round(1.0 - critical_found / critical_total, 4)

    steps_after_critical = None
    if critical_step is not None:
        steps_after_critical = max(step_count - critical_step, 0)

    over_recon = _over_reconnaissance_steps(events)

    belief_entropy_at_stop: float | None = None
    marginal_voi_at_stop: float | None = None
    for event in reversed(events):
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = event.get("payload", {})
        if payload.get("action", {}).get("type") != "stop":
            continue
        belief = payload.get("belief_state") or {}
        if "entropy" in belief:
            belief_entropy_at_stop = float(belief["entropy"])
        marginal_voi_at_stop = float(_marginal_value_post_critical(events, critical_step))
        break

    return {
        "coverage_at_stop": final_coverage,
        "critical_at_stop": final_coverage.get("critical", 0.0),
        "critical_discovery_step": critical_step,
        "steps_after_critical": steps_after_critical,
        "over_reconnaissance_steps": over_recon,
        "under_reconnaissance": under_recon,
        "belief_entropy_at_stop": belief_entropy_at_stop,
        "marginal_voi_at_stop": marginal_voi_at_stop,
    }


def compute_episode_metrics(episode_dir: Path | str, *, write: bool = True) -> dict[str, Any]:
    """Derive all episode metrics from logs and optionally write metrics.json."""
    root = Path(episode_dir)
    manifest, events = load_episode_events(root)
    scenario = _scenario_from_manifest(manifest)
    finished = next(e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED)
    fp = finished.get("payload", {})

    step_count = fp.get("step_count")
    termination_reason = fp.get("termination_reason")

    efficiency = compute_efficiency(events)
    stopping_quality = compute_stopping_quality(events, scenario)
    regret = _regret_vs_oracle(step_count, scenario)
    information_block = compute_information_metrics(events, stopping_quality)
    behaviour_block = compute_behaviour_metrics(events, scenario)
    extended_eff = compute_extended_efficiency(events, scenario, efficiency)
    marginal_post = _marginal_value_post_critical(
        events, stopping_quality.get("critical_discovery_step")
    )
    recon_block = {
        "discovery_latency": stopping_quality.get("critical_discovery_step"),
        "time_to_first_pivot": _first_pivot_step(events),
        "information_gain_total": efficiency.get("new_facts_total"),
        "oracle_alignment_score": _oracle_alignment_score(
            int(step_count) if step_count is not None else None, regret
        ),
    }

    metrics: dict[str, Any] = {
        "schema_version": METRICS_SCHEMA_VERSION,
        "episode_id": manifest.get("episode_id"),
        "experiment_id": manifest.get("experiment_id"),
        "strategy": manifest.get("strategy"),
        "seed": manifest.get("seed"),
        "scenario_id": manifest.get("scenario_id"),
        "scenario_sha256": manifest.get("scenario_sha256"),
        "observation_encoder": manifest.get("observation_encoder")
        or (manifest.get("annotations") or {}).get("observation_encoder"),
        "coverage": fp.get("final_coverage", {}),
        "information": information_block,
        "behaviour": behaviour_block,
        "efficiency": {
            **efficiency,
            **extended_eff,
            "scan_diversity": _scan_diversity(events),
        },
        "recon": recon_block,
        "cost": {
            "step_count": step_count,
            "scan_count": fp.get("scan_count"),
            "pivot_count": fp.get("pivot_count"),
            "duration_ms": fp.get("duration_ms"),
            "budget_remaining": _last_budget(events),
            "total_action_cost": _total_action_cost(events),
        },
        "redundancy": {
            "redundant_action_count": fp.get("redundant_action_count"),
            "redundancy_rate": _redundancy_rate(events),
        },
        "stopping": {
            **stopping_quality,
            "termination_reason": termination_reason,
            "voluntary_stop": termination_reason == "stop",
            "regret_vs_oracle_steps": regret,
            "marginal_value_post_critical": marginal_post,
        },
        "downstream_utility": evaluate_exploitation(events, scenario),
        "reward_total": fp.get("total_reward"),
    }

    rl_block = _rl_aggregates(events)
    if rl_block is not None:
        metrics["rl"] = rl_block

    metrics["reward_decomposition"] = _reward_decomposition(events)
    metrics["scan_quality"] = _scan_quality(events, scenario)

    idrf_block = compute_idrf_metrics(events)
    if idrf_block is not None:
        metrics["idrf"] = idrf_block

    if getattr(scenario, "uses_v2_instrument", False):
        from mrf.evaluation.metrics_v2 import (
            compute_information_block_v2,
            compute_stopping_block_v2,
        )

        info_v2 = compute_information_block_v2(events)
        stop_v2 = compute_stopping_block_v2(
            events,
            mission_threshold=scenario.objective_spec.confidence_threshold,
        )
        metrics["schema_version"] = "2.0"
        metrics["instrument_version"] = scenario.instrument_version
        metrics["information"] = {**metrics.get("information", {}), **info_v2}
        metrics["stopping"] = {**metrics.get("stopping", {}), **stop_v2}
        last_mission = _last_mission_probability(events)
        if last_mission is not None:
            metrics["stopping"]["mission_sufficiency_rate"] = float(
                last_mission >= scenario.objective_spec.confidence_threshold
            )
            metrics["stopping"]["mission_probability_final"] = last_mission

    info_gain = float(
        metrics.get("information", {}).get("total_info_gain")
        or metrics.get("information", {}).get("cumulative_information_gain")
        or 0
    )
    total_cost = float(metrics.get("cost", {}).get("total_action_cost") or 0)
    metrics["information"]["info_gain_per_cost"] = round(
        info_gain / max(total_cost, 1), 6
    )

    if write:
        out = root / "metrics.json"
        out.write_text(json.dumps(metrics, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return metrics


def _mean(values: list[float]) -> float:
    return round(statistics.mean(values), 4) if values else 0.0


def _mean_optional(values: list[float | int | None]) -> float:
    nums = [float(v) for v in values if v is not None]
    return _mean(nums)


def aggregate_summary(episode_metrics: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate episode metrics by strategy."""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for metrics in episode_metrics:
        strategy = metrics.get("strategy") or "unknown"
        grouped.setdefault(strategy, []).append(metrics)

    strategies: dict[str, Any] = {}
    for strategy, rows in sorted(grouped.items()):
        strategies[strategy] = {
            "run_count": len(rows),
            "episode_ids": [r.get("episode_id") for r in rows],
            "coverage": {
                "host_mean": _mean([r["coverage"]["host"] for r in rows]),
                "service_mean": _mean([r["coverage"]["service"] for r in rows]),
                "topology_mean": _mean([r["coverage"]["topology"] for r in rows]),
                "critical_mean": _mean([r["coverage"]["critical"] for r in rows]),
            },
            "efficiency": {
                "facts_per_action_mean": _mean([r["efficiency"]["facts_per_action"] for r in rows]),
                "facts_per_scan_mean": _mean([r["efficiency"]["facts_per_scan"] for r in rows]),
                "scan_efficiency_mean": _mean([r["efficiency"].get("scan_efficiency", 0) for r in rows]),
                "budget_utilisation_mean": _mean([r["efficiency"].get("budget_utilisation", 0) for r in rows]),
            },
            "information": {
                "coverage_velocity_mean": _mean_optional(
                    [r.get("information", {}).get("coverage_velocity") for r in rows]
                ),
                "marginal_facts_per_action_mean": _mean(
                    [r.get("information", {}).get("marginal_facts_per_action_mean", 0) for r in rows]
                ),
                "total_info_gain_mean": _mean_optional(
                    [r.get("information", {}).get("total_info_gain") for r in rows]
                ),
                "info_gain_per_step_mean": _mean_optional(
                    [r.get("information", {}).get("info_gain_per_step_mean") for r in rows]
                ),
                "info_gain_per_cost_mean": _mean_optional(
                    [r.get("information", {}).get("info_gain_per_cost") for r in rows]
                ),
            },
            "behaviour": {
                "action_entropy_mean": _mean([r.get("behaviour", {}).get("action_entropy", 0) for r in rows]),
                "oracle_step_match_rate_mean": _mean(
                    [r.get("behaviour", {}).get("oracle_step_match_rate", 0) for r in rows]
                ),
                "policy_divergence_rate_mean": _mean(
                    [r.get("behaviour", {}).get("policy_divergence_rate", 0) for r in rows]
                ),
                "redundant_scan_rate_mean": _mean(
                    [r.get("behaviour", {}).get("redundant_scan_rate", 0) for r in rows]
                ),
            },
            "cost": {
                "step_count_mean": _mean([float(r["cost"]["step_count"]) for r in rows]),
                "scan_count_mean": _mean([float(r["cost"]["scan_count"]) for r in rows]),
                "duration_ms_mean": _mean([float(r["cost"]["duration_ms"] or 0) for r in rows]),
            },
            "redundancy": {
                "redundancy_rate_mean": _mean([r["redundancy"]["redundancy_rate"] for r in rows]),
            },
            "downstream_utility": {
                "success_rate": _mean([1.0 if r["downstream_utility"]["success"] else 0.0 for r in rows]),
            },
            "stopping": {
                "steps_after_critical_mean": _mean_optional(
                    [r["stopping"]["steps_after_critical"] for r in rows]
                ),
                "steps_after_sufficiency_mean": _mean_optional(
                    [r.get("stopping", {}).get("steps_after_sufficiency") for r in rows]
                ),
                "critical_discovery_step_mean": _mean_optional(
                    [r["stopping"]["critical_discovery_step"] for r in rows]
                ),
                "over_reconnaissance_steps_mean": _mean_optional(
                    [r["stopping"].get("over_reconnaissance_steps") for r in rows]
                ),
                "regret_vs_oracle_steps_mean": _mean_optional(
                    [r["stopping"].get("regret_vs_oracle_steps") for r in rows]
                ),
                "marginal_value_post_critical_mean": _mean_optional(
                    [r["stopping"].get("marginal_value_post_critical") for r in rows]
                ),
                "marginal_voi_at_stop_mean": _mean_optional(
                    [r.get("stopping", {}).get("marginal_voi_at_stop") for r in rows]
                ),
                "belief_entropy_at_stop_mean": _mean_optional(
                    [r.get("stopping", {}).get("belief_entropy_at_stop") for r in rows]
                ),
                "mission_sufficiency_rate_mean": _mean_optional(
                    [r.get("stopping", {}).get("mission_sufficiency_rate") for r in rows]
                ),
                "voluntary_stop_rate": _mean(
                    [1.0 if r["stopping"].get("voluntary_stop") else 0.0 for r in rows]
                ),
                "under_reconnaissance_rate_mean": _mean(
                    [r["stopping"]["under_reconnaissance"] for r in rows]
                ),
            },
        }
        idrf_rows = [r["idrf"] for r in rows if r.get("idrf")]
        if idrf_rows:
            strategies[strategy]["idrf"] = {
                "knowledge_objects_revealed_mean": _mean_optional(
                    [x.get("knowledge_objects_revealed") for x in idrf_rows]
                ),
                "information_unlocks_fired_mean": _mean_optional(
                    [x.get("information_unlocks_fired") for x in idrf_rows]
                ),
                "unlock_latency_mean": _mean_optional([x.get("unlock_latency") for x in idrf_rows]),
                "unlock_efficiency_mean": _mean_optional(
                    [x.get("unlock_efficiency") for x in idrf_rows]
                ),
            }
        rl_rows = [r["rl"] for r in rows if r.get("rl")]
        if rl_rows:
            strategies[strategy]["rl"] = {
                "mean_q_margin_mean": _mean_optional([x.get("mean_q_margin") for x in rl_rows]),
                "unseen_state_rate_mean": _mean([x.get("unseen_state_rate", 0.0) for x in rl_rows]),
            }

    schema_version = METRICS_SCHEMA_VERSION
    if any(m.get("instrument_version") == "2.0" for m in episode_metrics):
        schema_version = "2.0"

    return {
        "schema_version": schema_version,
        "episode_count": len(episode_metrics),
        "strategies": strategies,
    }


def write_summary_csv(summary: dict[str, Any], path: Path | str) -> None:
    """Write a flat CSV summary for thesis tables."""
    out = Path(path)
    fieldnames = [
        "strategy",
        "run_count",
        "host_coverage_mean",
        "service_coverage_mean",
        "topology_coverage_mean",
        "critical_coverage_mean",
        "facts_per_action_mean",
        "facts_per_scan_mean",
        "step_count_mean",
        "scan_count_mean",
        "redundancy_rate_mean",
        "steps_after_critical_mean",
        "under_reconnaissance_rate_mean",
        "exploitation_success_rate",
    ]
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for strategy, data in summary.get("strategies", {}).items():
            writer.writerow(
                {
                    "strategy": strategy,
                    "run_count": data["run_count"],
                    "host_coverage_mean": data["coverage"]["host_mean"],
                    "service_coverage_mean": data["coverage"]["service_mean"],
                    "topology_coverage_mean": data["coverage"]["topology_mean"],
                    "critical_coverage_mean": data["coverage"]["critical_mean"],
                    "facts_per_action_mean": data["efficiency"]["facts_per_action_mean"],
                    "facts_per_scan_mean": data["efficiency"]["facts_per_scan_mean"],
                    "step_count_mean": data["cost"]["step_count_mean"],
                    "scan_count_mean": data["cost"]["scan_count_mean"],
                    "redundancy_rate_mean": data["redundancy"]["redundancy_rate_mean"],
                    "steps_after_critical_mean": data.get("stopping", {}).get(
                        "steps_after_critical_mean", 0.0
                    ),
                    "under_reconnaissance_rate_mean": data.get("stopping", {}).get(
                        "under_reconnaissance_rate_mean", 0.0
                    ),
                    "exploitation_success_rate": data["downstream_utility"]["success_rate"],
                }
            )


_SEED_METRICS_FIELDS = (
    "strategy",
    "seed",
    "episode_id",
    "scenario_id",
    "observation_encoder",
    "critical_coverage",
    "host_coverage",
    "service_coverage",
    "step_count",
    "scan_count",
    "regret_vs_oracle_steps",
    "steps_after_critical",
    "steps_after_sufficiency",
    "info_gain_per_cost",
    "unlock_latency",
)


def seed_metrics_row(metrics: dict[str, Any]) -> dict[str, Any]:
    """Flatten one episode metrics.json into a seed_metrics.csv row."""
    coverage = metrics.get("coverage") or {}
    cost = metrics.get("cost") or {}
    stopping = metrics.get("stopping") or {}
    information = metrics.get("information") or {}
    idrf = metrics.get("idrf") or {}
    return {
        "strategy": metrics.get("strategy"),
        "seed": metrics.get("seed"),
        "episode_id": metrics.get("episode_id"),
        "scenario_id": metrics.get("scenario_id"),
        "observation_encoder": metrics.get("observation_encoder"),
        "critical_coverage": coverage.get("critical"),
        "host_coverage": coverage.get("host"),
        "service_coverage": coverage.get("service"),
        "step_count": cost.get("step_count"),
        "scan_count": cost.get("scan_count"),
        "regret_vs_oracle_steps": stopping.get("regret_vs_oracle_steps"),
        "steps_after_critical": stopping.get("steps_after_critical"),
        "steps_after_sufficiency": stopping.get("steps_after_sufficiency"),
        "info_gain_per_cost": information.get("info_gain_per_cost"),
        "unlock_latency": idrf.get("unlock_latency"),
    }


def write_seed_metrics_csv(episode_metrics: list[dict[str, Any]], path: Path | str) -> Path:
    """Write one row per episode seed for confirmatory export / promote."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = [seed_metrics_row(m) for m in episode_metrics]
    rows.sort(key=lambda r: (str(r.get("strategy") or ""), int(r.get("seed") or 0)))
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(_SEED_METRICS_FIELDS))
        writer.writeheader()
        writer.writerows(rows)
    return out


def collect_episode_metrics_from_dir(episodes_root: Path | str) -> list[dict[str, Any]]:
    """Load written metrics.json files under an episodes/ directory."""
    root = Path(episodes_root)
    if not root.is_dir():
        return []
    rows: list[dict[str, Any]] = []
    for episode_path in sorted(p for p in root.iterdir() if p.is_dir()):
        metrics_path = episode_path / "metrics.json"
        if not metrics_path.is_file():
            continue
        try:
            rows.append(json.loads(metrics_path.read_text(encoding="utf-8")))
        except json.JSONDecodeError:
            continue
    return rows


def ensure_seed_metrics_csv(campaign_dir: Path | str) -> Path | None:
    """Write seed_metrics.csv at campaign root and tables/ if episode metrics exist."""
    root = Path(campaign_dir)
    episodes = root / "episodes"
    metrics_list = collect_episode_metrics_from_dir(episodes)
    if not metrics_list:
        return None
    primary = write_seed_metrics_csv(metrics_list, root / "seed_metrics.csv")
    tables = root / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    write_seed_metrics_csv(metrics_list, tables / "seed_metrics.csv")
    return primary


def recompute_experiment_metrics(experiment_id: str) -> dict[str, Any]:
    """Recompute metrics.json and summaries from frozen experiment logs."""
    root = experiment_dir(experiment_id)
    episodes_root = root / "episodes"
    if not episodes_root.is_dir():
        raise FileNotFoundError(f"experiment episodes not found: {episodes_root}")

    episode_metrics: list[dict[str, Any]] = []
    episode_index: list[dict[str, Any]] = []
    for episode_path in sorted(p for p in episodes_root.iterdir() if p.is_dir()):
        if not (episode_path / "events.jsonl").is_file():
            continue
        _, events = load_episode_events(episode_path)
        if not any(e.get("event_type") == EVENT_EPISODE_FINISHED for e in events):
            continue
        metrics = compute_episode_metrics(episode_path, write=True)
        episode_metrics.append(metrics)
        episode_index.append(
            {
                "episode_id": metrics.get("episode_id"),
                "strategy": metrics.get("strategy"),
                "seed": metrics.get("seed"),
                "metrics_path": str((episode_path / "metrics.json").relative_to(root)),
            }
        )

    summary = aggregate_summary(episode_metrics)
    summary_path = root / "summary.json"
    csv_path = root / "summary.csv"
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_summary_csv(summary, csv_path)
    write_seed_metrics_csv(episode_metrics, root / "seed_metrics.csv")
    tables_dir = root / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)
    write_seed_metrics_csv(episode_metrics, tables_dir / "seed_metrics.csv")

    experiment_doc_path = root / "experiment.json"
    if experiment_doc_path.is_file():
        experiment_doc = json.loads(experiment_doc_path.read_text(encoding="utf-8"))
    else:
        experiment_doc = {"experiment_id": experiment_id}
    experiment_doc["episodes"] = episode_index
    experiment_doc["summary_path"] = "summary.json"
    experiment_doc_path.write_text(json.dumps(experiment_doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    return summary
