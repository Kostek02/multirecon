"""Rule-based heuristic strategy.

Uses EnvState knowledge + valid_actions only — dont peek at oracle fields
(critical_assets, host.role, ground_truth.services).
"""

from __future__ import annotations

from envs.action import Action, ActionType, valid_actions, validate_action
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import Scenario
from mrf.strategy.registry import register_strategy
from strategy.heuristic_rules import HEURISTIC_RULES, HEURISTIC_RULES_DOC
from strategy.base import Strategy

HEURISTIC_RULES_DOC = HEURISTIC_RULES_DOC  # re-export for describe-strategy


def _subnet_for_ip(scenario: Scenario, ip: str) -> str | None:
    host = scenario.hosts_by_ip.get(ip)
    return host.subnet if host else None


def _discovered_ips_on_subnet(state: EnvState, scenario: Scenario, subnet: str) -> set[str]:
    return {
        ip
        for ip in state.knowledge.discovered_hosts
        if _subnet_for_ip(scenario, ip) == subnet
    }


def _host_needs_enumeration(state: EnvState, host_ip: str) -> bool:
    if host_ip not in state.knowledge.discovered_hosts:
        return False
    ports = state.knowledge.discovered_hosts[host_ip].get("ports", [])
    services = state.knowledge.discovered_services.get(host_ip, set())
    return not ports and not services


def _subnet_needs_service_scan(state: EnvState, scenario: Scenario, subnet: str) -> bool:
    for ip in _discovered_ips_on_subnet(state, scenario, subnet):
        if _host_needs_enumeration(state, ip):
            return True
        ports = state.knowledge.discovered_hosts[ip].get("ports", [])
        services = state.knowledge.discovered_services.get(ip, set())
        if ports and not services:
            return True
    return False


def _subnet_has_no_discovered_hosts(state: EnvState, scenario: Scenario, subnet: str) -> bool:
    return len(_discovered_ips_on_subnet(state, scenario, subnet)) == 0


def _catalogue_satisfied(state: EnvState, scenario: Scenario) -> bool:
    discovered: set[str] = set()
    for services in state.knowledge.discovered_services.values():
        discovered.update(services)
    return all(service in discovered for service in scenario.service_catalogue)


def _pivot_unlocks_new_subnet(state: EnvState, scenario: Scenario, host_id: str) -> bool:
    host = scenario.hosts_by_id.get(host_id)
    if host is None or not host.pivot_targets:
        return False
    reachability = state.reachability
    assert reachability is not None
    before = set(reachability.reachable_subnets)
    return any(target not in before for target in host.pivot_targets)


def _budget_pressure(scenario: Scenario, state: EnvState) -> bool:
    """R6: switch to host_discovery when budget is low (methodology-derived threshold)."""
    threshold = max(8, int(scenario.action_budget * 0.35))
    return state.budget_remaining <= threshold


def _try_action(action: Action, state: EnvState, scenario: Scenario) -> Action | None:
    if validate_action(action, state, scenario) is None:
        return action
    return None


def _pick_first(
    candidates: list[Action],
    state: EnvState,
    scenario: Scenario,
) -> Action | None:
    for action in candidates:
        chosen = _try_action(action, state, scenario)
        if chosen is not None:
            return chosen
    return None


def build_rule_evaluation_trace(state: EnvState, scenario: Scenario) -> list[dict[str, object]]:
    """Evaluate R1–R7 predicates for decision audit logging."""
    reachability = state.reachability
    assert reachability is not None
    legal = valid_actions(state, scenario)
    non_stop = [a for a in legal if a.type is not ActionType.STOP]
    pressure = _budget_pressure(scenario, state)
    catalogue_sat = _catalogue_satisfied(state, scenario)

    pivot_candidates = [
        a
        for a in non_stop
        if a.type is ActionType.PIVOT
        and a.target_host is not None
        and _pivot_unlocks_new_subnet(state, scenario, a.target_host)
    ]
    service_scan_targets = [
        Action(type=ActionType.SERVICE_SCAN, target_subnet=subnet)
        for subnet in sorted(reachability.reachable_subnets)
        if _subnet_needs_service_scan(state, scenario, subnet)
    ]
    host_discovery_targets = [
        Action(type=ActionType.HOST_DISCOVERY, target_subnet=subnet)
        for subnet in sorted(reachability.reachable_subnets)
        if _subnet_has_no_discovered_hosts(state, scenario, subnet)
    ]
    pressure_targets = [
        Action(type=ActionType.HOST_DISCOVERY, target_subnet=subnet)
        for subnet in sorted(reachability.reachable_subnets)
        if _subnet_needs_service_scan(state, scenario, subnet)
    ]

    return [
        {"rule": "R1", "predicate": "catalogue_satisfied", "matched": catalogue_sat, "candidate_count": 1 if catalogue_sat else 0},
        {"rule": "R2", "predicate": "pivot_unlocks_subnet", "matched": bool(pivot_candidates), "candidate_count": len(pivot_candidates)},
        {"rule": "R3", "predicate": "service_scan_not_under_pressure", "matched": bool(service_scan_targets) and not pressure, "candidate_count": len(service_scan_targets)},
        {"rule": "R4", "predicate": "host_discovery_empty_subnet", "matched": bool(host_discovery_targets), "candidate_count": len(host_discovery_targets)},
        {"rule": "R5", "predicate": "service_scan_retry", "matched": bool(service_scan_targets) and not pressure, "candidate_count": len(service_scan_targets)},
        {"rule": "R6", "predicate": "budget_pressure_host_discovery", "matched": bool(pressure_targets) and pressure, "candidate_count": len(pressure_targets)},
        {"rule": "R7", "predicate": "fallback_or_stop", "matched": state.budget_remaining <= 0 or not non_stop, "candidate_count": len(non_stop)},
    ]


@register_strategy
class HeuristicStrategy(Strategy):
    """Deterministic rule policy; observation-fair (no oracle peeking)."""

    name = "heuristic"
    last_heuristic_rule: str | None = None
    last_rule_evaluation_trace: list[dict[str, object]] | None = None

    def select_action(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> Action:
        self.last_heuristic_rule = None
        self.last_rule_evaluation_trace = build_rule_evaluation_trace(state, scenario)
        if state.budget_remaining <= 0:
            self.last_heuristic_rule = "R7"
            return Action(type=ActionType.STOP)

        reachability = state.reachability
        assert reachability is not None
        legal = valid_actions(state, scenario)
        non_stop = [a for a in legal if a.type is not ActionType.STOP]

        if _catalogue_satisfied(state, scenario):
            stop = _pick_first([Action(type=ActionType.STOP)], state, scenario)
            if stop is not None:
                self.last_heuristic_rule = "R1"
                return stop

        pivot_candidates = [
            a
            for a in non_stop
            if a.type is ActionType.PIVOT
            and a.target_host is not None
            and _pivot_unlocks_new_subnet(state, scenario, a.target_host)
        ]
        chosen = _pick_first(sorted(pivot_candidates, key=lambda a: a.target_host or ""), state, scenario)
        if chosen is not None:
            self.last_heuristic_rule = "R2"
            return chosen

        service_scan_targets = [
            Action(type=ActionType.SERVICE_SCAN, target_subnet=subnet)
            for subnet in sorted(reachability.reachable_subnets)
            if _subnet_needs_service_scan(state, scenario, subnet)
        ]
        pressure = _budget_pressure(scenario, state)
        if not pressure:
            chosen = _pick_first(service_scan_targets, state, scenario)
            if chosen is not None:
                self.last_heuristic_rule = "R3"
                return chosen

        host_discovery_targets = [
            Action(type=ActionType.HOST_DISCOVERY, target_subnet=subnet)
            for subnet in sorted(reachability.reachable_subnets)
            if _subnet_has_no_discovered_hosts(state, scenario, subnet)
        ]
        chosen = _pick_first(host_discovery_targets, state, scenario)
        if chosen is not None:
            self.last_heuristic_rule = "R4"
            return chosen

        if not pressure:
            chosen = _pick_first(service_scan_targets, state, scenario)
            if chosen is not None:
                self.last_heuristic_rule = "R5"
                return chosen

        if pressure:
            pressure_targets = [
                Action(type=ActionType.HOST_DISCOVERY, target_subnet=subnet)
                for subnet in sorted(reachability.reachable_subnets)
                if _subnet_needs_service_scan(state, scenario, subnet)
            ]
            chosen = _pick_first(pressure_targets, state, scenario)
            if chosen is not None:
                self.last_heuristic_rule = "R6"
                return chosen

        if not non_stop:
            self.last_heuristic_rule = "R7"
            return Action(type=ActionType.STOP)

        chosen = _pick_first(sorted(non_stop, key=lambda a: (a.type.value, a.target_subnet or "", a.target_host or "")), state, scenario)
        if chosen is not None:
            self.last_heuristic_rule = "R7"
            return chosen

        self.last_heuristic_rule = "R7"
        return Action(type=ActionType.STOP)
