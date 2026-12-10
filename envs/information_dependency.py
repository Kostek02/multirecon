"""Information Dependency Graph (IDRF) — knowledge reveals and unlock evaluation."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from envs.knowledge_state import KnowledgeState
    from envs.reachability import ReachabilityState
    from mrf.scenario.schema import InformationPrerequisite, Scenario


def global_knowledge_objects(knowledge: KnowledgeState) -> set[str]:
    """All knowledge object ids acquired across hosts."""
    acquired: set[str] = set()
    for objs in knowledge.discovered_knowledge_objects.values():
        acquired.update(objs)
    return acquired


def prerequisites_satisfied(
    knowledge: KnowledgeState,
    prereq: InformationPrerequisite,
    *,
    host_ip: str | None = None,
) -> bool:
    """Return True when all information prerequisites are met."""
    acquired = global_knowledge_objects(knowledge)
    if prereq.knowledge_objects and not all(k in acquired for k in prereq.knowledge_objects):
        return False
    if prereq.services:
        if host_ip is None:
            return False
        host_services = knowledge.discovered_services.get(host_ip, set())
        if not all(s in host_services for s in prereq.services):
            return False
    return True


def reveal_knowledge_on_scan(
    knowledge: KnowledgeState,
    scenario: Scenario,
    *,
    scanned_host_ips: set[str],
) -> list[str]:
    """Reveal authored knowledge objects for scanned hosts. Returns newly acquired ids."""
    if not scenario.knowledge_catalogue:
        return []
    newly: list[str] = []
    catalogue_ids = {ko.id for ko in scenario.knowledge_catalogue}
    for host in scenario.hosts:
        if host.ip not in scanned_host_ips:
            continue
        for obj_id in host.knowledge_objects:
            if obj_id not in catalogue_ids:
                continue
            host_objs = knowledge.discovered_knowledge_objects.setdefault(host.ip, set())
            if obj_id not in host_objs:
                host_objs.add(obj_id)
                newly.append(obj_id)
    return newly


def evaluate_information_unlocks(
    knowledge: KnowledgeState,
    reachability: ReachabilityState,
    scenario: Scenario,
) -> list[str]:
    """Apply pending knowledge unlocks. Returns ids of newly fired unlocks."""
    if not scenario.information_unlocks:
        return []
    acquired = global_knowledge_objects(knowledge)
    fired: list[str] = []
    for unlock in scenario.information_unlocks:
        if unlock.id in reachability.fired_unlocks:
            continue
        if not all(req in acquired for req in unlock.requires):
            continue
        reachability.fired_unlocks.add(unlock.id)
        for subnet in unlock.effects.reachable_subnets:
            if subnet not in reachability.reachable_subnets:
                reachability.reachable_subnets.add(subnet)
        for host_id in unlock.effects.pivot_hosts:
            reachability.enabled_pivot_hosts.add(host_id)
        fired.append(unlock.id)
    return fired


def pending_unlock_requirements(scenario: Scenario, knowledge: KnowledgeState) -> set[str]:
    """Knowledge object ids still required to fire at least one pending unlock."""
    if not scenario.information_unlocks:
        return set()
    acquired = global_knowledge_objects(knowledge)
    pending: set[str] = set()
    for unlock in scenario.information_unlocks:
        missing = [r for r in unlock.requires if r not in acquired]
        pending.update(missing)
    return pending


def unlock_value_for_object(scenario: Scenario, object_id: str) -> float:
    """Authored downstream value: subnets + pivot hosts unlocked by objects requiring this id."""
    if not scenario.information_unlocks:
        return 0.0
    value = 0.0
    for unlock in scenario.information_unlocks:
        if object_id not in unlock.requires:
            continue
        value += len(unlock.effects.reachable_subnets) * 2.0
        value += len(unlock.effects.pivot_hosts) * 1.5
    return value


def hosts_bearing_knowledge(scenario: Scenario, object_id: str) -> list[str]:
    """Host IPs that may reveal a knowledge object on service_scan."""
    return [h.ip for h in scenario.hosts if object_id in h.knowledge_objects]
