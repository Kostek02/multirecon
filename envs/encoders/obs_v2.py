"""Observation encoder V2 — rich structured features for function approximation.

Per-host service bitsets, discovery/critical flags, subnet reachability, pivot discovery,
and normalised budget/step/global counters.
"""

from __future__ import annotations

from envs.encoders.base import ObservationEncoder, ObservationVector
from envs.encoders.critical_proxy import critical_discovered_from_knowledge
from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from envs.state import EnvState
from mrf.config import Scenario


class ObsV2Encoder(ObservationEncoder):
    id = "obs_v2"
    version = "1.0"

    def encode(
        self,
        state: KnowledgeState,
        scenario: Scenario,
        reachability: ReachabilityState | None = None,
        *,
        env_state: EnvState | None = None,
    ) -> ObservationVector:
        discovered_ips = set(state.discovered_hosts.keys())
        budget = scenario.action_budget or 1
        steps = env_state.steps if env_state else 0
        budget_remaining = env_state.budget_remaining if env_state else budget

        features: list[float] = []

        for host in scenario.hosts:
            host_services = state.discovered_services.get(host.ip, set())
            for svc in scenario.service_catalogue:
                features.append(1.0 if svc in host_services else 0.0)
            features.append(1.0 if host.ip in discovered_ips else 0.0)
            features.append(
                critical_discovered_from_knowledge(host.ip, state, scenario)
            )

        subnet_ids = [s.id for s in scenario.subnets]
        reachable_subnets = reachability.reachable_subnets if reachability else set(subnet_ids[:1])
        for subnet_id in subnet_ids:
            features.append(1.0 if subnet_id in reachable_subnets else 0.0)

        pivot_hosts = list((scenario.ground_truth or {}).get("pivot_hosts", {}).keys())
        for pivot_id in pivot_hosts:
            host = scenario.hosts_by_id.get(pivot_id)
            discovered = host is not None and host.ip in discovered_ips
            features.append(1.0 if discovered else 0.0)

        features.extend(
            [
                budget_remaining / budget,
                steps / budget,
                state.host_count() / max(len(scenario.hosts), 1),
                state.service_count() / max(len(scenario.hosts) * len(scenario.service_catalogue), 1),
                len(reachable_subnets) / max(len(subnet_ids), 1),
            ]
        )
        return features

    def size(self, scenario: Scenario) -> int:
        n_hosts = len(scenario.hosts)
        n_services = len(scenario.service_catalogue)
        n_subnets = len(scenario.subnets)
        n_pivots = len((scenario.ground_truth or {}).get("pivot_hosts", {}))
        return (
            n_hosts * (n_services + 2)
            + n_subnets
            + n_pivots
            + 5
        )
