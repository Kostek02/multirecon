"""Coverage ratios relative to scenario ground truth."""

from __future__ import annotations

from typing import Any

from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from mrf.config import Scenario


def _discovered_host_ids(knowledge: KnowledgeState, scenario: Scenario) -> set[str]:
    ids: set[str] = set()
    for ip in knowledge.discovered_hosts:
        host = scenario.hosts_by_ip.get(ip)
        if host is not None:
            ids.add(host.id)
    return ids


def _discovered_service_pairs(knowledge: KnowledgeState, scenario: Scenario) -> set[tuple[str, str]]:
    pairs: set[tuple[str, str]] = set()
    for ip, services in knowledge.discovered_services.items():
        host = scenario.hosts_by_ip.get(ip)
        if host is None:
            continue
        for service in services:
            pairs.add((host.id, service))
    return pairs


def _ground_truth_service_pairs(ground_truth: dict[str, Any]) -> set[tuple[str, str]]:
    pairs: set[tuple[str, str]] = set()
    services_map = ground_truth.get("services", {})
    if not isinstance(services_map, dict):
        return pairs
    for host_id, services in services_map.items():
        if isinstance(services, list):
            for service in services:
                pairs.add((host_id, service))
    return pairs


def _ratio(found: int, total: int) -> float:
    """Ratio in [0, 1]. Caller must reject empty ground-truth before invoking."""
    if total <= 0:
        raise ValueError("coverage ground-truth set is empty")
    return round(found / total, 4)


def compute_coverage(
    knowledge: KnowledgeState,
    reachability: ReachabilityState | None,
    scenario: Scenario,
) -> dict[str, float]:
    """Compute host/service/topology/critical coverage ratios.

    critical_coverage = |discovered ∩ critical_hosts| / |critical_hosts|.
    Empty critical_hosts (or empty host/subnet GT used below) is an error, not 1.0.
    """
    ground_truth = scenario.ground_truth
    gt_hosts = set(ground_truth.get("hosts", []))
    gt_subnets = set(ground_truth.get("subnets", []))
    gt_critical = set(ground_truth.get("critical_hosts", []))
    gt_services = _ground_truth_service_pairs(ground_truth)

    if not gt_critical:
        raise ValueError("scenario.ground_truth.critical_hosts must be non-empty")
    if not gt_hosts:
        raise ValueError("scenario.ground_truth.hosts must be non-empty")
    if not gt_subnets:
        raise ValueError("scenario.ground_truth.subnets must be non-empty")

    discovered_ids = _discovered_host_ids(knowledge, scenario)
    discovered_services = _discovered_service_pairs(knowledge, scenario)
    reachable = reachability.reachable_subnets if reachability else set()

    # Services GT may be empty on host-only scenarios; treat as 1.0 only then.
    service_ratio = (
        1.0
        if not gt_services
        else _ratio(len(discovered_services & gt_services), len(gt_services))
    )

    return {
        "host": _ratio(len(discovered_ids & gt_hosts), len(gt_hosts)),
        "service": service_ratio,
        "topology": _ratio(len(reachable & gt_subnets), len(gt_subnets)),
        "critical": _ratio(len(discovered_ids & gt_critical), len(gt_critical)),
    }
