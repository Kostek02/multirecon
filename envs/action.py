"""Action space, validation, and masking for reconnaissance MDP."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from envs.state import EnvState
from mrf.config import Scenario


class ActionType(str, Enum):
    HOST_DISCOVERY = "host_discovery"
    SERVICE_SCAN = "service_scan"
    SUBNET_DISCOVERY = "subnet_discovery"
    PIVOT = "pivot"
    STOP = "stop"


@dataclass(frozen=True)
class Action:
    """High-level reconnaissance action."""

    type: ActionType
    target_subnet: str | None = None
    target_host: str | None = None

    def cost(self, scenario: Scenario) -> int:
        return scenario.action_costs[self.type.value]


def validate_action(action: Action, state: EnvState, scenario: Scenario) -> str | None:
    """Return an error message if the action is invalid, else None."""
    if state.budget_remaining <= 0 and action.type is not ActionType.STOP:
        return "action budget exhausted"

    if action.type is ActionType.STOP:
        return None

    cost = action.cost(scenario)
    if cost > state.budget_remaining:
        return "insufficient budget for action cost"

    if action.type in (ActionType.HOST_DISCOVERY, ActionType.SERVICE_SCAN, ActionType.SUBNET_DISCOVERY):
        if not action.target_subnet:
            return f"{action.type.value} requires target_subnet"
        if not state.reachability.can_scan_subnet(action.target_subnet):
            return f"subnet not reachable: {action.target_subnet}"

    if action.type is ActionType.PIVOT:
        if not action.target_host:
            return "pivot requires target_host"
        host = scenario.hosts_by_id.get(action.target_host)
        if host is None:
            return f"unknown host: {action.target_host}"
        discovered = set(state.knowledge.discovered_hosts)
        if not scenario.host_discovered(action.target_host, discovered):
            return f"host not discovered: {action.target_host}"
        if not host.pivot_targets:
            return f"host is not a pivot: {action.target_host}"
        if scenario.pivot_requires_role and host.role != "pivot":
            return f"host role does not allow pivot: {action.target_host}"
        if action.target_host in state.reachability.executed_pivots:
            return f"pivot already executed: {action.target_host}"
        if host.information_prerequisites is not None:
            from envs.information_dependency import prerequisites_satisfied

            if not prerequisites_satisfied(
                state.knowledge,
                host.information_prerequisites,
                host_ip=host.ip,
            ):
                missing = [
                    k
                    for k in host.information_prerequisites.knowledge_objects
                    if not state.knowledge.has_knowledge_object(k)
                ]
                if missing:
                    return f"information prerequisites not met: missing knowledge {', '.join(missing)}"
                return "information prerequisites not met"

    return None


def all_action_types() -> tuple[ActionType, ...]:
    return tuple(ActionType)


def valid_actions(state: EnvState, scenario: Scenario) -> list[Action]:
    """Return legal actions from current reachability and budget (Q-Learning mask)."""
    """Return all legal actions for the current state."""
    reachability = state.reachability
    assert reachability is not None

    discovered_ips = set(state.knowledge.discovered_hosts)
    candidates: list[Action] = [Action(type=ActionType.STOP)]

    for subnet in sorted(reachability.reachable_subnets):
        for action_type in (
            ActionType.HOST_DISCOVERY,
            ActionType.SERVICE_SCAN,
            ActionType.SUBNET_DISCOVERY,
        ):
            candidates.append(Action(type=action_type, target_subnet=subnet))

    for host in scenario.hosts:
        if not host.pivot_targets:
            continue
        if scenario.pivot_requires_role and host.role != "pivot":
            continue
        if scenario.host_discovered(host.id, discovered_ips):
            candidates.append(Action(type=ActionType.PIVOT, target_host=host.id))

    return [action for action in candidates if validate_action(action, state, scenario) is None]
