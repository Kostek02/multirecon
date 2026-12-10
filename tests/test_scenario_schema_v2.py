"""Tests for v2 schema extensions (detection, deception, objectives)."""

from __future__ import annotations

import shutil
import textwrap
from pathlib import Path

import pytest
import yaml

from mrf.scenario.schema import (
    DeceptionProfile,
    DetectionModel,
    ObjectiveSpec,
    ScenarioValidationError,
    validate_scenario_document,
)

REPO = Path(__file__).resolve().parents[1]


def _minimal_scenario_yaml(extra: str = "") -> dict:
    base = textwrap.dedent(
        f"""
        scenario:
          id: schema_test
          name: Schema Test
          difficulty: low
          deployment:
            compose_file: scenarios/tiny_office/docker-compose.yml
            build_context_root: prototype/docker
          initial_reachable_subnets: [dmz]
          subnets:
            - {{id: dmz, cidr: 10.10.1.0/24, docker_network: docker_mrf_dmz, initially_reachable: true}}
            - {{id: internal, cidr: 10.10.2.0/24, docker_network: docker_mrf_internal, initially_reachable: false, internal: true}}
          service_catalogue: [ssh, http, mysql]
          action_costs:
            host_discovery: 1
            service_scan: 3
            subnet_discovery: 2
            pivot: 2
            stop: 0
          reward_weights:
            new_host: 10.0
            new_service: 5.0
            new_subnet: 15.0
            pivot_unlock: 20.0
            redundancy_penalty: -2.0
          episode:
            action_budget: 20
            scan_semantics: distinct
          fixtures:
            root: fixtures
            map:
              service_scan:
                dmz: tiny_office_dmz_scan.xml
                internal: tiny_office_internal_scan.xml
              host_discovery:
                dmz: tiny_office_dmz_host_discovery.xml
                internal: tiny_office_internal_host_discovery.xml
              subnet_discovery:
                dmz: tiny_office_dmz_host_discovery.xml
                internal: tiny_office_internal_host_discovery.xml
          hosts:
            - {{id: web01, hostname: web01, container: mrf-web01, ip: 10.10.1.11, subnet: dmz, role: standard, services: [{{name: http, port: 80}}]}}
            - {{id: jump01, hostname: jump01, container: mrf-jump01, ip: 10.10.1.12, subnet: dmz, role: pivot, services: [{{name: ssh, port: 22}}], pivot_targets: [internal]}}
            - {{id: db01, hostname: db01, container: mrf-db01, ip: 10.10.2.20, subnet: internal, role: critical, services: [{{name: mysql, port: 3306}}], critical: true}}
          critical_assets: [db01]
          ground_truth:
            hosts: [web01, jump01, db01]
            subnets: [dmz, internal]
            services: {{web01: [http], jump01: [ssh], db01: [mysql]}}
            critical_hosts: [db01]
            pivot_hosts:
              jump01: [internal]
            scan_ranges:
              dmz: 10.10.1.11-13
              internal: 10.10.2.20-21
          {extra}
        """
    )
    return yaml.safe_load(base)


def test_detection_model_parses(tmp_path: Path):
    raw = _minimal_scenario_yaml(
        """
          detection_model:
            enabled: true
            alerts_per_scan: 2
            alert_threshold: 4
            budget_penalty_per_alert: 1
        """
    )
    path = tmp_path / "scenario.yaml"
    path.write_text(yaml.dump(raw), encoding="utf-8")
    # Point fixtures at real tiny_office fixtures
    pkg = tmp_path
    fixtures = REPO / "scenarios" / "tiny_office" / "fixtures"
    (pkg / "fixtures").mkdir()
    for name in (
        "tiny_office_dmz_scan.xml",
        "tiny_office_internal_scan.xml",
        "tiny_office_dmz_host_discovery.xml",
    ):
        shutil.copy(fixtures / name, pkg / "fixtures" / name)
    # Map internal host_discovery to dmz copy for minimal test
    shutil.copy(
        fixtures / "tiny_office_dmz_host_discovery.xml",
        pkg / "fixtures" / "tiny_office_internal_host_discovery.xml",
    )
    scenario = validate_scenario_document(raw, scenario_path=path, repo_root=REPO)
    assert scenario.detection_model.enabled
    assert scenario.detection_model.alerts_per_scan == 2


def test_deception_profile_parses(tmp_path: Path):
    raw = _minimal_scenario_yaml(
        """
          deception_profile:
            enabled: true
            false_hosts:
              - ip: 10.10.1.99
                services: [ssh]
                role: phantom
        """
    )
    path = tmp_path / "scenario.yaml"
    path.write_text(yaml.dump(raw), encoding="utf-8")
    fixtures = REPO / "scenarios" / "tiny_office" / "fixtures"
    (path.parent / "fixtures").mkdir()
    for name in (
        "tiny_office_dmz_scan.xml",
        "tiny_office_internal_scan.xml",
        "tiny_office_dmz_host_discovery.xml",
    ):
        shutil.copy(fixtures / name, path.parent / "fixtures" / name)
    shutil.copy(
        fixtures / "tiny_office_dmz_host_discovery.xml",
        path.parent / "fixtures" / "tiny_office_internal_host_discovery.xml",
    )
    scenario = validate_scenario_document(raw, scenario_path=path, repo_root=REPO)
    assert scenario.deception_profile.enabled
    assert len(scenario.deception_profile.false_hosts) == 1


def test_objective_spec_invalid_mode():
    with pytest.raises(ScenarioValidationError):
        ObjectiveSpec(mode="invalid")
