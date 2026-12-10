"""Subnet reachability and pivot execution (abstract pivot model, D006)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mrf.config import Scenario


@dataclass
class ReachabilityState:
    """Tracks which subnets are scannable (D006 abstract pivot)."""

    reachable_subnets: set[str] = field(default_factory=set)
    executed_pivots: set[str] = field(default_factory=set)
    fired_unlocks: set[str] = field(default_factory=set)
    enabled_pivot_hosts: set[str] = field(default_factory=set)

    def __post_init__(self) -> None:
        if not self.reachable_subnets:
            self.reachable_subnets = {"dmz"}

    @classmethod
    def from_scenario(cls, scenario: Scenario) -> ReachabilityState:
        return cls(reachable_subnets=set(scenario.initial_reachable_subnets))

    def can_scan_subnet(self, subnet: str) -> bool:
        return subnet in self.reachable_subnets

    def can_pivot(self, host_id: str, pivot_targets: list[str], host_discovered: bool) -> bool:
        return host_discovered and host_id not in self.executed_pivots and bool(pivot_targets)

    def execute_pivot(self, host_id: str, pivot_targets: list[str]) -> list[str]:
        """Unlock pivot target subnets. Returns newly reachable subnet names."""
        if host_id in self.executed_pivots:
            return []

        self.executed_pivots.add(host_id)
        unlocked = []
        for subnet in pivot_targets:
            if subnet not in self.reachable_subnets:
                self.reachable_subnets.add(subnet)
                unlocked.append(subnet)
        return unlocked
