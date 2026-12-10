"""WP1: scenario construct validity and scientific model charter."""

from mrf.benchmark.registry import load_registry, scenario_sha256
from mrf.benchmark.validate import ACTION_PTES_PHASES, validate_benchmark
from mrf.config import load_scenario_by_id
from mrf.report.scenario import generate_scenario_report


def test_all_canonical_scenarios_pass_validation():
    for sid in ("tiny_office", "small_office", "budget_pressure_v1"):
        result = validate_benchmark(load_scenario_by_id(sid))
        assert result.passed, f"{sid}: {[e.message for e in result.errors]}"


def test_scenario_reports_include_scientific_model():
    for sid in ("tiny_office", "small_office", "budget_pressure_v1"):
        report = generate_scenario_report(load_scenario_by_id(sid))
        assert "## Scientific model" in report
        assert "## Threat boundary" in report
        assert "Action–phase mapping" in report


def test_apex_enterprise_excluded_from_confirmatory_scope():
    scenario = load_scenario_by_id("apex_enterprise_v1")
    assert scenario.benchmark is not None
    assert scenario.benchmark.confirmatory_scope is False
    assert scenario.benchmark.validation_status == "validated_offline"


def test_small_office_training_gates():
    result = validate_benchmark(load_scenario_by_id("small_office"))
    codes = {e.code for e in result.errors}
    assert "budget_band_violation" not in codes
    assert "distractor_ineffective" not in codes


def test_small_office_single_path_documented():
    """Canonical small_office has one optimal path — ftp01 is decoy not alternate route."""
    scenario = load_scenario_by_id("small_office")
    pivot_hosts = scenario.ground_truth.get("pivot_hosts", {})
    assert pivot_hosts == {"jump01": ["user_lan"], "files01": ["server_lan"]}
    ftp = next(h for h in scenario.hosts if h.id == "ftp01")
    assert ftp.role == "distractor"
    assert not ftp.pivot_targets


def test_action_phase_mapping_complete():
    scenario = load_scenario_by_id("small_office")
    for action in ACTION_PTES_PHASES:
        assert action in scenario.action_costs


def test_registry_matches_live_scenario_sha():
    registry = load_registry()
    for sid, entry in registry.get("scenarios", {}).items():
        assert entry["sha256"] == scenario_sha256(sid)
