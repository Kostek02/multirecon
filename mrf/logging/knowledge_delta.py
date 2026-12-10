"""Structured knowledge deltas for research logging."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from mrf.config import Scenario


def _host_id_for_ip(scenario: Scenario, ip: str) -> str | None:
    host = scenario.hosts_by_ip.get(ip)
    return host.id if host else None


def compute_knowledge_delta(
    before: KnowledgeState,
    after: KnowledgeState,
    scenario: Scenario,
    *,
    subnets_unlocked: list[str] | None = None,
) -> dict[str, Any]:
    """Compare knowledge before/after a step; return structured discovery delta."""
    new_hosts: list[dict[str, str]] = []
    for ip in after.discovered_hosts:
        if ip not in before.discovered_hosts:
            host_id = _host_id_for_ip(scenario, ip)
            if host_id:
                new_hosts.append({"id": host_id, "ip": ip})

    new_services: list[dict[str, str]] = []
    for ip, services in after.discovered_services.items():
        before_services = before.discovered_services.get(ip, set())
        host_id = _host_id_for_ip(scenario, ip)
        if not host_id:
            continue
        for service in services - before_services:
            new_services.append({"host_id": host_id, "service": service})

    return {
        "new_hosts": new_hosts,
        "new_services": new_services,
        "subnets_unlocked": list(subnets_unlocked or []),
    }


def snapshot_knowledge(knowledge: KnowledgeState) -> KnowledgeState:
    """Deep copy knowledge state for before/after comparison."""
    return deepcopy(knowledge)
