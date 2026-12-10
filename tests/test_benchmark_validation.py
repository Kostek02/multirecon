"""Tests for static benchmark validation."""

import json

from mrf.benchmark.validate import validate_benchmark
from mrf.config import load_scenario_by_id
from mrf.logging.provenance import file_sha256


def test_tiny_office_static_validation_passes():
    scenario = load_scenario_by_id("tiny_office")
    result = validate_benchmark(scenario)
    assert result.passed
    assert len(result.oracle_path) == 4
    assert result.oracle_path[-1].action == "stop"


def test_tiny_office_no_distractor_warning():
    scenario = load_scenario_by_id("tiny_office")
    result = validate_benchmark(scenario)
    codes = {w.code for w in result.warnings}
    assert "distractor_ineffective" not in codes


def test_tiny_office_oracle_action_cost():
    scenario = load_scenario_by_id("tiny_office")
    result = validate_benchmark(scenario)
    assert result.expected_action_cost == 8  # 3 + 2 + 3 + 0


def test_small_office_static_validation_passes():
    scenario = load_scenario_by_id("small_office")
    result = validate_benchmark(scenario)
    assert result.passed
    assert len(result.oracle_path) == 6
    assert result.expected_action_cost == 13  # 3+2+3+2+3+0


def test_small_office_distinct_scan_semantics_no_distractor_warning():
    scenario = load_scenario_by_id("small_office")
    result = validate_benchmark(scenario)
    codes = {w.code for w in result.warnings}
    assert "distractor_ineffective" not in codes


def test_small_office_oracle_pivot_order_executable():
    scenario = load_scenario_by_id("small_office")
    result = validate_benchmark(scenario)
    pivot_hosts = [step.target_host for step in result.oracle_path if step.action == "pivot"]
    assert pivot_hosts == ["jump01", "files01"]


def test_small_office_oracle_matches_readme_narrative():
    scenario = load_scenario_by_id("small_office")
    result = validate_benchmark(scenario)
    actions = [
        (step.action, step.target_subnet or step.target_host)
        for step in result.oracle_path
        if step.action != "stop"
    ]
    assert actions == [
        ("service_scan", "dmz"),
        ("pivot", "jump01"),
        ("service_scan", "user_lan"),
        ("pivot", "files01"),
        ("service_scan", "server_lan"),
    ]


def test_budget_pressure_static_validation_passes():
    scenario = load_scenario_by_id("budget_pressure_v1")
    result = validate_benchmark(scenario)
    assert result.passed
    assert len(result.oracle_path) >= 4


def test_synthetic_manifest_warns_missing_nmap_version():
    scenario = load_scenario_by_id("small_office")
    result = validate_benchmark(scenario)
    codes = {w.code for w in result.warnings}
    assert "synthetic_fixture_manifest" in codes


def test_fixture_manifest_sha_matches_scenario():
    for sid in ("tiny_office", "small_office"):
        scenario = load_scenario_by_id(sid)
        assert scenario.fixtures_dir is not None
        manifest_path = scenario.fixtures_dir / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        actual = file_sha256(scenario.path)
        assert manifest["scenario_sha256"] == actual

        result = validate_benchmark(scenario)
        codes = {e.code for e in result.errors}
        assert "fixture_manifest_sha_mismatch" not in codes
