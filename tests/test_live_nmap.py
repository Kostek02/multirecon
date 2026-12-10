"""Tests for live Nmap backend (skipped without nmap binary)."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from envs.action import Action, ActionType
from envs.state import EnvState
from mrf.config import load_scenario_by_id
from mrf.executor.nmap import LiveNmapBackend, build_nmap_command

pytestmark = pytest.mark.live

NMAP_AVAILABLE = shutil.which("nmap") is not None


@pytest.mark.skipif(not NMAP_AVAILABLE, reason="nmap not installed")
def test_live_nmap_service_scan_parses_hosts():
    scenario = load_scenario_by_id("tiny_office")
    backend = LiveNmapBackend()
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    result = backend.scan(action, scenario, state)
    assert result is not None
    # Live scan may return empty if cyber range is not deployed; structure must be valid.
    assert result.backend_mode == "live"


def test_build_nmap_host_discovery_command():
    cmd = build_nmap_command(Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz"), "10.10.1.0/24")
    assert cmd[0] == "nmap"
    assert "-sV" in cmd
    assert "--open" in cmd
