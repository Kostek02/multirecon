"""Factored Bernoulli belief over reconnaissance slots (agent-visible only)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from mrf.config import Scenario


@dataclass
class BeliefState:
    """Probabilistic belief — no oracle fields."""

    host_existence: dict[str, float] = field(default_factory=dict)
    service_presence: dict[str, dict[str, float]] = field(default_factory=dict)
    mission_probability: float = 0.0

    @classmethod
    def initial(cls, scenario: Scenario) -> BeliefState:
        """Uniform priors over hosts/services in initially reachable subnets."""
        model = scenario.belief_model
        p_host = model.p_host_prior
        p_svc = model.p_service_given_host
        reachable = set(scenario.initial_reachable_subnets)
        host_existence: dict[str, float] = {}
        service_presence: dict[str, dict[str, float]] = {}
        for host in scenario.hosts:
            if host.subnet not in reachable:
                continue
            host_existence[host.ip] = p_host
            service_presence[host.ip] = {
                svc.name: p_svc for svc in host.services
            }
        belief = cls(
            host_existence=host_existence,
            service_presence=service_presence,
        )
        belief.mission_probability = belief._compute_mission_probability(scenario)
        return belief

    def copy(self) -> BeliefState:
        return BeliefState(
            host_existence=dict(self.host_existence),
            service_presence={ip: dict(svcs) for ip, svcs in self.service_presence.items()},
            mission_probability=self.mission_probability,
        )

    def _compute_mission_probability(self, scenario: Scenario) -> float:
        """P(mission sufficient) from belief over objective markers (no oracle)."""
        spec = scenario.objective_spec
        markers = spec.markers
        if not markers:
            return 0.0
        threshold = spec.confidence_threshold
        marker_probs: list[float] = []
        for marker in markers:
            if marker.type == "service":
                found = False
                for ip, services in self.service_presence.items():
                    p_host = self.host_existence.get(ip, 0.0)
                    p_svc = services.get(marker.name, 0.0)
                    marker_probs.append(p_host * p_svc)
                    if p_host * p_svc >= threshold:
                        found = True
                if not found and marker_probs:
                    pass
            elif marker.type == "subnet_reached":
                # Belief cannot observe unreached subnets without reachability — use 0 until pivot
                marker_probs.append(0.0)
        if not marker_probs:
            return 0.0
        if spec.require_all_markers:
            return round(min(marker_probs), 6)
        return round(max(marker_probs), 6)

    def refresh_mission_probability(self, scenario: Scenario, reachable_subnets: set[str]) -> None:
        """Update mission probability including subnet_reached markers."""
        spec = scenario.objective_spec
        marker_probs: list[float] = []
        for marker in spec.markers:
            if marker.type == "service":
                probs = []
                for ip, services in self.service_presence.items():
                    p_host = self.host_existence.get(ip, 0.0)
                    p_svc = services.get(marker.name, 0.0)
                    probs.append(p_host * p_svc)
                marker_probs.append(max(probs) if probs else 0.0)
            elif marker.type == "subnet_reached":
                marker_probs.append(1.0 if marker.name in reachable_subnets else 0.0)
        if not marker_probs:
            self.mission_probability = 0.0
            return
        if spec.require_all_markers:
            self.mission_probability = round(min(marker_probs), 6)
        else:
            self.mission_probability = round(max(marker_probs), 6)

    def sufficient_stats(self) -> dict[str, Any]:
        """Logging-friendly summary without oracle."""
        uncertain_hosts = sum(
            1 for p in self.host_existence.values() if 0.01 < p < 0.99
        )
        uncertain_services = sum(
            1 for svcs in self.service_presence.values() for p in svcs.values() if 0.01 < p < 0.99
        )
        return {
            "uncertain_hosts": uncertain_hosts,
            "uncertain_services": uncertain_services,
            "known_hosts": sum(1 for p in self.host_existence.values() if p >= 0.99),
            "known_services": sum(
                1 for svcs in self.service_presence.values() for p in svcs.values() if p >= 0.99
            ),
            "mission_probability": self.mission_probability,
        }
