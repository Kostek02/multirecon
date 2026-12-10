"""Tests for live range preflight probe."""

from __future__ import annotations

import shutil
from unittest.mock import MagicMock, patch

import pytest

from envs.action import ActionType
from mrf.benchmark.validate import probe_live_range
from mrf.config import load_scenario_by_id
from mrf.logging.provenance import nmap_version

pytestmark = pytest.mark.live


def test_nmap_version_returns_string():
    version = nmap_version()
    assert isinstance(version, str)
    assert version


@pytest.mark.skipif(shutil.which("nmap") is None, reason="nmap not installed")
def test_probe_live_range_without_deploy_may_fail():
    """Probe structure is valid even when range is not deployed."""
    scenario = load_scenario_by_id("tiny_office")
    result = probe_live_range(scenario)
    assert result.nmap_version
    assert result.subnet == "dmz"
    assert result.scan_range == "10.10.1.11-13"
    assert isinstance(result.passed, bool)
    assert isinstance(result.host_count, int)


def test_probe_live_range_no_nmap_on_path():
    scenario = load_scenario_by_id("tiny_office")
    with patch("mrf.benchmark.validate.shutil.which", return_value=None):
        result = probe_live_range(scenario)
    assert not result.passed
    assert "PATH" in result.message


def test_probe_live_range_empty_scan_result():
    scenario = load_scenario_by_id("tiny_office")
    mock_scan = MagicMock()
    mock_scan.parsed_hosts = []

    with patch("mrf.benchmark.validate.shutil.which", return_value="/usr/bin/nmap"):
        with patch("mrf.executor.nmap.LiveNmapBackend.scan", return_value=mock_scan):
            result = probe_live_range(scenario)
    assert not result.passed
    assert result.host_count == 0
    assert "routing" in result.message.lower() or "no hosts" in result.message.lower()


def test_probe_live_range_success():
    scenario = load_scenario_by_id("tiny_office")
    mock_scan = MagicMock()
    mock_scan.parsed_hosts = [{"host": "10.10.1.11", "services": [], "ports": []}]

    with patch("mrf.benchmark.validate.shutil.which", return_value="/usr/bin/nmap"):
        with patch("mrf.executor.nmap.LiveNmapBackend.scan", return_value=mock_scan):
            with patch("mrf.benchmark.validate.nmap_version", return_value="7.98"):
                result = probe_live_range(scenario)
    assert result.passed
    assert result.host_count == 1
    assert result.nmap_version == "7.98"
