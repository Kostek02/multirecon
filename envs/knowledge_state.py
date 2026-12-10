"""Discovered hosts and services — the agent-visible information state.

Knowledge is merged from parsed Nmap output only; optional ``ground_truth_filter``
drops phantom IPs before merge (construct validity on training/evaluation tiers).
Observations and metrics derive from this state, not from scenario oracle fields.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


def filter_parsed_to_known_hosts(
    parsed_hosts: list[dict[str, Any]],
    known_ips: set[str],
) -> tuple[list[dict[str, Any]], int]:
    """Drop scan artefacts for IPs outside scenario ground truth."""
    kept: list[dict[str, Any]] = []
    filtered = 0
    for entry in parsed_hosts:
        if entry.get("host") in known_ips:
            kept.append(entry)
        else:
            filtered += 1
    return kept, filtered


@dataclass
class KnowledgeState:
    """Agent-visible accumulated facts from reconnaissance."""

    discovered_hosts: dict[str, dict[str, Any]] = field(default_factory=dict)
    discovered_services: dict[str, set[str]] = field(default_factory=dict)
    discovered_knowledge_objects: dict[str, set[str]] = field(default_factory=dict)

    def has_knowledge_object(self, object_id: str) -> bool:
        """Return True if a knowledge object has been acquired from any host."""
        return any(object_id in objs for objs in self.discovered_knowledge_objects.values())

    def knowledge_object_count(self) -> int:
        return sum(len(objs) for objs in self.discovered_knowledge_objects.values())

    def update_from_parsed(self, parsed_hosts: list[dict[str, Any]]) -> int:
        """Merge parser output. Returns count of newly discovered facts."""
        new_facts = 0

        for entry in parsed_hosts:
            host = entry["host"]
            if host not in self.discovered_hosts:
                self.discovered_hosts[host] = {"ports": []}
                new_facts += 1

            host_ports = self.discovered_hosts[host].setdefault("ports", [])
            known_port_ids = {p["port"] for p in host_ports if isinstance(p.get("port"), int)}

            for port_info in entry.get("ports", []):
                if port_info.get("port") not in known_port_ids:
                    host_ports.append(port_info)
                    known_port_ids.add(port_info["port"])
                    new_facts += 1

            services = self.discovered_services.setdefault(host, set())
            for service in entry.get("services", []):
                if service not in services:
                    services.add(service)
                    new_facts += 1

        return new_facts

    def host_count(self) -> int:
        return len(self.discovered_hosts)

    def service_count(self) -> int:
        return sum(len(s) for s in self.discovered_services.values())
