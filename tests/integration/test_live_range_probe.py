"""Integration test: live Nmap probe against deployed scenarios."""

from __future__ import annotations

import shutil

import pytest

from mrf.benchmark.validate import probe_live_range
from mrf.config import load_scenario_by_id
from mrf.scenario.docker import ScenarioDocker

pytestmark = [pytest.mark.docker, pytest.mark.live]

NMAP_AVAILABLE = shutil.which("nmap") is not None


@pytest.fixture
def docker_available() -> None:
    if shutil.which("docker") is None:
        pytest.skip("docker not installed")


@pytest.mark.parametrize("scenario_id", ["tiny_office", "small_office"])
@pytest.mark.skipif(not NMAP_AVAILABLE, reason="nmap not installed")
def test_live_probe_against_deployed_scenario(docker_available, scenario_id: str):
    scenario = load_scenario_by_id(scenario_id)
    manager = ScenarioDocker(scenario, health_timeout_seconds=120.0)

    try:
        deploy = manager.reset()
        assert deploy.success, deploy.error

        probe = probe_live_range(scenario)
        assert probe.passed, probe.message
        assert probe.host_count >= 1
        assert probe.subnet == "dmz"
    finally:
        manager.down()
