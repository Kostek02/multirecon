"""Tests for scenario loading."""

from pathlib import Path

from mrf.config import load_scenario

ROOT = Path(__file__).resolve().parents[1]
TINY_OFFICE = ROOT / "scenarios" / "tiny_office" / "scenario.yaml"


def test_load_tiny_office():
    scenario = load_scenario(TINY_OFFICE)
    assert scenario.id == "tiny_office"
    assert len(scenario.hosts) == 4
    assert scenario.service_catalogue == ("ssh", "http", "mysql")
    assert scenario.observation_size == 6
    assert scenario.critical_assets == ("db01",)
    assert scenario.hosts_by_id["jump01"].pivot_targets == ("internal",)


def test_ground_truth_matches_hosts():
    scenario = load_scenario(TINY_OFFICE)
    gt = scenario.ground_truth
    assert set(gt["hosts"]) == {h.id for h in scenario.hosts}
    assert scenario.host_discovered("jump01", {"10.10.1.12"})
