"""Bayesian belief updates from scan observations (agent-visible likelihoods)."""

from __future__ import annotations

from typing import Any

from envs.belief.belief_state import BeliefState
from mrf.config import Scenario


def _bayes(prior: float, likelihood_pos: float, likelihood_neg: float) -> float:
    denom = prior * likelihood_pos + (1.0 - prior) * likelihood_neg
    if denom <= 0.0:
        return prior
    return min(max((prior * likelihood_pos) / denom, 0.0), 1.0)


def update_belief_from_scan(
    belief: BeliefState,
    parsed_hosts: list[dict[str, Any]],
    *,
    scenario: Scenario,
    scan_failed: bool = False,
) -> BeliefState:
    """Update belief from parsed scan results using observation model likelihoods."""
    if scan_failed:
        return belief

    model = scenario.observation_model
    det_p = model.detection_p if model.enabled else 1.0
    fn_rate = 1.0 - det_p if model.enabled else 0.0

    updated = belief.copy()
    observed_ips: set[str] = set()

    for entry in parsed_hosts:
        ip = entry.get("host")
        if not ip:
            continue
        observed_ips.add(ip)
        if ip not in updated.host_existence:
            # Unknown slot — treat as potential false positive
            updated.host_existence[ip] = _bayes(
                scenario.belief_model.p_host_prior,
                det_p,
                model.false_positive_rate if model.enabled else 0.0,
            )
            updated.service_presence.setdefault(ip, {})
        else:
            updated.host_existence[ip] = _bayes(
                updated.host_existence[ip],
                det_p,
                fn_rate,
            )
        services = set(entry.get("services", []))
        svc_map = updated.service_presence.setdefault(ip, {})
        for svc_name in services:
            prior = svc_map.get(svc_name, scenario.belief_model.p_service_given_host)
            svc_map[svc_name] = _bayes(prior, det_p, fn_rate)

    # Hosts not in scan: slight decrease in P(exists) for slots we expected to see
    for ip, prior in list(updated.host_existence.items()):
        if ip in observed_ips:
            continue
        if prior < 0.99:
            updated.host_existence[ip] = _bayes(prior, fn_rate, 1.0 - fn_rate)

    reachable = set(scenario.initial_reachable_subnets)
    updated.refresh_mission_probability(scenario, reachable)
    return updated


def update_belief_on_subnet_unlock(
    belief: BeliefState,
    scenario: Scenario,
    newly_reachable: list[str],
    current_reachable: set[str],
) -> BeliefState:
    """Add prior slots for hosts in newly unlocked subnets."""
    updated = belief.copy()
    p_host = scenario.belief_model.p_host_prior
    p_svc = scenario.belief_model.p_service_given_host
    for subnet in newly_reachable:
        for host in scenario.hosts:
            if host.subnet != subnet:
                continue
            if host.ip not in updated.host_existence:
                updated.host_existence[host.ip] = p_host
                updated.service_presence[host.ip] = {
                    svc.name: p_svc for svc in host.services
                }
    all_reachable = set(current_reachable) | set(newly_reachable)
    updated.refresh_mission_probability(scenario, all_reachable)
    return updated
