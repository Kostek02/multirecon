"""Observation encoder V3 — fixed schema with uncertainty channels (no oracle)."""

from __future__ import annotations

from envs.encoders.base import ObservationEncoder, ObservationVector
from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from envs.state import EnvState
from mrf.config import Scenario

H_MAX = 64
S_MAX = 8
GLOBAL_DIM = 8


class ObsV3Encoder(ObservationEncoder):
    id = "obs_v3"
    version = "1.0"

    def encode(
        self,
        state: KnowledgeState,
        scenario: Scenario,
        reachability: ReachabilityState | None = None,
        *,
        env_state: EnvState | None = None,
    ) -> ObservationVector:
        budget = scenario.action_budget or 1
        steps = env_state.steps if env_state else 0
        budget_remaining = env_state.budget_remaining if env_state else budget
        belief = env_state.belief if env_state else None

        features: list[float] = []
        entropy_norm = 0.0
        mission_prob = 0.0
        if belief is not None:
            from envs.belief.entropy import belief_entropy

            raw_entropy = belief_entropy(belief)
            max_slots = max(len(belief.host_existence) * (1 + len(scenario.service_catalogue)), 1)
            entropy_norm = min(raw_entropy / max_slots, 1.0)
            mission_prob = belief.mission_probability

        features.extend(
            [
                budget_remaining / budget,
                steps / budget,
                entropy_norm,
                mission_prob,
                len(reachability.reachable_subnets if reachability else []) / max(len(scenario.subnets), 1),
                (env_state.alert_count / budget) if env_state else 0.0,
                0.0,
                1.0,
            ]
        )

        subnet_ids = [s.id for s in scenario.subnets][:S_MAX]
        reachable = reachability.reachable_subnets if reachability else set()
        for i in range(S_MAX):
            if i < len(subnet_ids):
                sid = subnet_ids[i]
                features.extend(
                    [
                        1.0 if sid in reachable else 0.0,
                        0.0,
                        0.0,
                        0.0,
                        0.0,
                    ]
                )
            else:
                features.extend([0.0] * 5)

        hosts = list(scenario.hosts)[:H_MAX]
        discovered_ips = set(state.discovered_hosts.keys())
        catalogue = scenario.service_catalogue
        for i in range(H_MAX):
            if i < len(hosts):
                host = hosts[i]
                p_host = belief.host_existence.get(host.ip, 0.0) if belief else (
                    1.0 if host.ip in discovered_ips else 0.0
                )
                features.append(p_host)
                features.append(1.0 if host.ip in discovered_ips else 0.0)
                host_svcs = state.discovered_services.get(host.ip, set())
                for svc in catalogue:
                    if belief is not None:
                        p_svc = belief.service_presence.get(host.ip, {}).get(svc, 0.0)
                        features.append(p_svc)
                    else:
                        features.append(1.0 if svc in host_svcs else 0.0)
                features.append(0.0)  # last_scanned_age placeholder
            else:
                pad = 3 + len(catalogue)
                features.extend([0.0] * pad)

        return features

    def size(self, scenario: Scenario) -> int:
        return GLOBAL_DIM + S_MAX * 5 + H_MAX * (3 + len(scenario.service_catalogue))
