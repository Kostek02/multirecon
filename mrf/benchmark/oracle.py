"""Oracle path helpers — derive scripted human actions from benchmark validator."""

from __future__ import annotations

from envs.action import Action, ActionType
from mrf.benchmark.validate import validate_benchmark
from mrf.config import Scenario, load_scenario_by_id


def oracle_actions_for_scenario(scenario: Scenario | str) -> list[dict[str, str | None]]:
    """Return oracle action dicts suitable for experiment YAML human.scripted blocks."""
    if isinstance(scenario, str):
        scenario = load_scenario_by_id(scenario)
    result = validate_benchmark(scenario)
    actions: list[dict[str, str | None]] = []
    for step in result.oracle_path:
        if step.action == "stop":
            actions.append({"type": "stop"})
        elif step.action == "pivot":
            actions.append({"type": "pivot", "target_host": step.target_host})
        elif step.action in ("service_scan", "host_discovery", "subnet_discovery"):
            actions.append({"type": step.action, "target_subnet": step.target_subnet})
    return actions


def oracle_action_objects(scenario: Scenario | str) -> tuple[Action, ...]:
    """Return oracle as Action tuple for HumanStrategy."""
    raw = oracle_actions_for_scenario(scenario)
    return tuple(
        Action(
            type=ActionType(item["type"]),
            target_subnet=item.get("target_subnet"),
            target_host=item.get("target_host"),
        )
        for item in raw
    )
