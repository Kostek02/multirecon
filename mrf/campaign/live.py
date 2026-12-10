"""Live scenario deploy/teardown for campaign orchestrator."""

from __future__ import annotations

from dataclasses import dataclass

from mrf.scenario.docker import ScenarioDocker
from mrf.scenario.loader import load_scenario_by_id


@dataclass
class LiveDeployResult:
    success: bool
    message: str


def deploy_scenario(scenario_id: str, *, build: bool = True) -> LiveDeployResult:
    """Deploy scenario Docker stack via mrf-reset equivalent."""
    scenario = load_scenario_by_id(scenario_id)
    result = ScenarioDocker(scenario).reset(build=build)
    if result.success:
        return LiveDeployResult(
            success=True,
            message=f"{scenario_id} ready ({len(result.containers)} containers, {result.duration_seconds:.1f}s)",
        )
    return LiveDeployResult(success=False, message=result.error or "deploy failed")


def teardown_scenario(scenario_id: str) -> LiveDeployResult:
    """Stop scenario Docker stack."""
    scenario = load_scenario_by_id(scenario_id)
    ScenarioDocker(scenario).down()
    return LiveDeployResult(success=True, message=f"{scenario_id} stopped")
