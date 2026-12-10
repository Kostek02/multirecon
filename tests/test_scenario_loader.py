"""Tests for scenario schema validation."""

import pytest

from mrf.scenario.loader import load_scenario
from mrf.scenario.schema import ScenarioValidationError, repo_root_from_scenario_path, validate_scenario_document


def test_tiny_office_passes_validation():
    scenario = load_scenario()
    assert scenario.id == "tiny_office"
    assert len(scenario.container_names) == 4
    assert scenario.compose_file.is_file()
    assert scenario.build_context_root.is_dir()


def test_missing_scenario_root_raises():
    with pytest.raises(ScenarioValidationError, match="scenario must be a mapping"):
        validate_scenario_document({}, scenario_path=load_scenario().path, repo_root=repo_root_from_scenario_path(load_scenario().path))


def test_missing_action_cost_raises(tmp_path):
    base = load_scenario()
    repo_root = repo_root_from_scenario_path(base.path)
    raw = {
        "scenario": {
            "id": "bad",
            "name": "Bad",
            "deployment": {
                "compose_file": str(base.compose_file.relative_to(repo_root)),
                "build_context_root": str(base.build_context_root.relative_to(repo_root)),
            },
            "initial_reachable_subnets": ["dmz"],
            "subnets": [{"id": "dmz", "cidr": "10.0.0.0/24", "docker_network": "net", "initially_reachable": True}],
            "service_catalogue": ["ssh"],
            "action_costs": {"host_discovery": 1},
            "reward_weights": {
                "new_host": 1,
                "new_service": 1,
                "new_subnet": 1,
                "pivot_unlock": 1,
                "redundancy_penalty": -1,
            },
            "hosts": [
                {
                    "id": "h1",
                    "hostname": "h1",
                    "container": "c1",
                    "ip": "10.0.0.1",
                    "subnet": "dmz",
                    "role": "standard",
                    "services": [{"name": "ssh", "port": 22}],
                }
            ],
            "critical_assets": ["h1"],
            "ground_truth": {
                "hosts": ["h1"],
                "critical_hosts": ["h1"],
                "pivot_hosts": {},
            },
        }
    }
    with pytest.raises(ScenarioValidationError, match="action_costs missing keys"):
        validate_scenario_document(raw, scenario_path=tmp_path / "bad.yaml", repo_root=repo_root_from_scenario_path(base.path))
