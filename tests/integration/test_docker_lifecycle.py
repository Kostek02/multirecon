"""Docker lifecycle integration tests (require Docker)."""

from __future__ import annotations

import shutil

import pytest

from mrf.scenario.docker import ScenarioDocker
from mrf.scenario.loader import load_scenario_by_id

pytestmark = pytest.mark.docker


@pytest.fixture
def docker_available() -> None:
    if shutil.which("docker") is None:
        pytest.skip("docker not installed")


@pytest.mark.parametrize(
    ("scenario_id", "expected_containers"),
    [
        ("tiny_office", 4),
        ("small_office", 8),
    ],
)
def test_scenario_reset_and_health(docker_available, scenario_id: str, expected_containers: int):
    scenario = load_scenario_by_id(scenario_id)
    manager = ScenarioDocker(scenario, health_timeout_seconds=120.0)

    try:
        result = manager.reset()
        assert result.success, result.error
        assert len(result.containers) == expected_containers
        assert result.duration_seconds > 0

        health = manager.healthcheck()
        assert health.healthy
        assert set(health.running) == set(scenario.container_names)
    finally:
        manager.down()
