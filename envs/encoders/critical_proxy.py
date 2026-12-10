"""Mission-progress proxy from knowledge state only.

Skips ``host.critical`` / ``critical_assets`` — same facts a heuristic can see.
"""

from __future__ import annotations

from envs.knowledge_state import KnowledgeState
from mrf.config import Scenario

# Catalogue services that signal mission progress when discovered on a host.
_MISSION_SERVICE_MARKERS = frozenset({"mysql", "ftp", "postgresql", "mssql"})


def critical_discovered_from_knowledge(
    host_ip: str,
    knowledge: KnowledgeState,
    scenario: Scenario,
) -> float:
    """Return 1.0 when a host carries a mission-marker service from knowledge only."""
    if host_ip not in knowledge.discovered_hosts:
        return 0.0
    services = knowledge.discovered_services.get(host_ip, set())
    markers = _MISSION_SERVICE_MARKERS & set(scenario.service_catalogue)
    if markers and markers & services:
        return 1.0
    return 0.0
