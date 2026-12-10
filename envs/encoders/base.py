"""Observation encoder base class and registry."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from envs.knowledge_state import KnowledgeState
    from envs.reachability import ReachabilityState
    from envs.state import EnvState
    from mrf.config import Scenario

ObservationVector = list[int] | list[float]


class ObservationEncoder(ABC):
    """Versioned observation encoder — selectable independent variable in experiments."""

    id: str
    version: str

    @abstractmethod
    def encode(
        self,
        state: KnowledgeState,
        scenario: Scenario,
        reachability: ReachabilityState | None = None,
        *,
        env_state: EnvState | None = None,
    ) -> ObservationVector:
        """Project knowledge + reachability (+ optional env state) to a fixed vector."""

    @abstractmethod
    def size(self, scenario: Scenario) -> int:
        """Fixed observation dimension for this scenario."""

    def metadata(self) -> dict[str, str]:
        return {"observation_encoder": self.id, "observation_encoder_version": self.version}


DEFAULT_OBSERVATION_ENCODER = "obs_v1"
SUPPORTED_OBSERVATION_ENCODERS = frozenset({"obs_v1", "obs_v2", "obs_v3"})
