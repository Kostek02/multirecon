"""Episode state container combining knowledge, reachability, belief, and budget."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from mrf.config import Scenario

if TYPE_CHECKING:
    from envs.belief.belief_state import BeliefState


@dataclass
class EnvState:
    """Mutable episode state passed between ``step()`` calls.

    ``knowledge`` holds discovered facts; ``reachability`` tracks scannable subnets
    and executed pivots. ``belief`` holds agent-visible uncertainty (V2 instrument).
    Budget and reward accumulate for metrics and termination.
    """

    scenario: Scenario
    knowledge: KnowledgeState = field(default_factory=KnowledgeState)
    reachability: ReachabilityState | None = None
    belief: BeliefState | None = None
    budget_remaining: int = 0
    total_reward: float = 0.0
    steps: int = 0
    alert_count: int = 0
    detection_penalties: int = 0
    last_critical_coverage: float = 0.0
    critical_discovery_step: int | None = None
    mission_sufficiency_step: int | None = None
    last_entropy: float = 0.0
    last_voi_scores: dict[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.reachability is None:
            self.reachability = ReachabilityState.from_scenario(self.scenario)
        if self.budget_remaining == 0:
            self.budget_remaining = self.scenario.action_budget
        if self.scenario.uses_v2_instrument and self.belief is None:
            from envs.belief.belief_state import BeliefState

            self.belief = BeliefState.initial(self.scenario)
            from envs.belief.entropy import belief_entropy

            self.last_entropy = belief_entropy(self.belief)

    @classmethod
    def initial(cls, scenario: Scenario) -> EnvState:
        return cls(scenario=scenario)

    def discovered_ips(self) -> set[str]:
        return set(self.knowledge.discovered_hosts.keys())
