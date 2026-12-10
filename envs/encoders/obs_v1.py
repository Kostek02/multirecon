"""Observation encoder V1 — frozen baseline for reproducibility.

Layout: [service_flag × len(catalogue), host_count, service_count, reachable_subnet_count]
"""

from __future__ import annotations

from envs.encoders.base import ObservationEncoder, ObservationVector
from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from envs.state import EnvState
from mrf.config import Scenario


class ObsV1Encoder(ObservationEncoder):
    id = "obs_v1"
    version = "1.0"

    def encode(
        self,
        state: KnowledgeState,
        scenario: Scenario,
        reachability: ReachabilityState | None = None,
        *,
        env_state: EnvState | None = None,
    ) -> ObservationVector:
        all_services: set[str] = set()
        for services in state.discovered_services.values():
            all_services.update(services)

        flags: list[int] = [1 if svc in all_services else 0 for svc in scenario.service_catalogue]
        flags.append(state.host_count())
        flags.append(state.service_count())
        reachable = len(reachability.reachable_subnets) if reachability else 1
        flags.append(reachable)
        return flags

    def size(self, scenario: Scenario) -> int:
        return len(scenario.service_catalogue) + 3
