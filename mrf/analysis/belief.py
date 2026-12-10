"""Belief-state sufficient statistics and information-theoretic metrics (v2)."""

from __future__ import annotations

import math
from typing import Any

from mrf.config import Scenario
from envs.state import EnvState


def belief_sufficient_stats(state: EnvState, scenario: Scenario) -> dict[str, int]:
    """Counts for belief entropy: unknown hosts/services in reachable subnets."""
    reachability = state.reachability
    if reachability is None:
        return {
            "unknown_hosts": 0,
            "unknown_services": 0,
            "known_hosts": 0,
            "known_services": 0,
            "reachable_subnets": 0,
        }

    reachable = set(reachability.reachable_subnets)
    gt_hosts = [h for h in scenario.hosts if h.subnet in reachable]
    discovered_ips = set(state.knowledge.discovered_hosts.keys())

    unknown_hosts = sum(1 for h in gt_hosts if h.ip not in discovered_ips)
    known_hosts = len(gt_hosts) - unknown_hosts

    unknown_services = 0
    known_services = 0
    for host in gt_hosts:
        for svc in host.services:
            key = (host.ip, svc.name)
            if host.ip in state.knowledge.discovered_services:
                if svc.name in state.knowledge.discovered_services[host.ip]:
                    known_services += 1
                else:
                    unknown_services += 1
            else:
                unknown_services += 1

    return {
        "unknown_hosts": unknown_hosts,
        "known_hosts": known_hosts,
        "unknown_services": unknown_services,
        "known_services": known_services,
        "reachable_subnets": len(reachable),
    }


def belief_entropy(state: EnvState, scenario: Scenario) -> float:
    """Shannon entropy over uniform belief on unknown host/service slots."""
    stats = belief_sufficient_stats(state, scenario)
    unknown = stats["unknown_hosts"] + stats["unknown_services"]
    if unknown <= 0:
        return 0.0
    p = 1.0 / unknown
    return round(-unknown * p * math.log2(p), 4)


def scan_quality_vs_ground_truth(
    parsed_hosts: list[dict[str, Any]],
    scenario: Scenario,
    *,
    target_subnet: str | None,
) -> dict[str, float]:
    """Precision/recall of scan detections vs ground truth on target subnet."""
    if target_subnet is None:
        return {"scan_precision": 1.0, "scan_recall": 1.0, "true_positives": 0, "false_positives": 0}

    gt_ips = {h.ip for h in scenario.hosts if h.subnet == target_subnet}
    detected_ips = {h.get("host") for h in parsed_hosts if h.get("host")}
    detected_ips.discard(None)

    if not gt_ips and not detected_ips:
        return {"scan_precision": 1.0, "scan_recall": 1.0, "true_positives": 0, "false_positives": 0}

    tp = len(detected_ips & gt_ips)
    fp = len(detected_ips - gt_ips)
    fn = len(gt_ips - detected_ips)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 1.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 1.0
    return {
        "scan_precision": round(precision, 4),
        "scan_recall": round(recall, 4),
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
    }
