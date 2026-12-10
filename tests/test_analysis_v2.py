"""Tests for belief metrics and bootstrap CIs."""

from __future__ import annotations

from dataclasses import replace

from mrf.analysis.bootstrap import bootstrap_ci
from mrf.analysis.belief import belief_entropy, scan_quality_vs_ground_truth
from mrf.config import load_scenario_by_id
from envs.state import EnvState


def test_bootstrap_ci_n30():
    values = list(range(1, 31))
    ci = bootstrap_ci([float(v) for v in values], seed=42)
    assert ci["n"] == 30
    assert ci["ci_low"] is not None
    assert ci["ci_high"] is not None
    assert ci["ci_low"] <= ci["mean"] <= ci["ci_high"]


def test_scan_quality_perfect():
    scenario = load_scenario_by_id("tiny_office")
    host = scenario.hosts[0]
    parsed = [{"host": host.ip, "services": [], "ports": []}]
    q = scan_quality_vs_ground_truth(parsed, scenario, target_subnet=host.subnet)
    assert q["scan_precision"] == 1.0
    assert q["true_positives"] >= 1


def test_stochastic_false_positive_parser_format():
    """False positives must match parse_nmap_xml host dict shape."""
    from envs.action import Action, ActionType
    from envs.knowledge_state import KnowledgeState
    from mrf.executor.scan_backend import StochasticFixtureBackend
    from mrf.scenario.schema import ObservationModel

    scenario = load_scenario_by_id("stopping_voi")
    scenario = replace(
        scenario,
        observation_model=ObservationModel(
            enabled=True, detection_p=1.0, false_positive_rate=1.0, scan_failure_p=0.0
        ),
    )
    backend = StochasticFixtureBackend(seed=99)
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    result = backend.scan(action, scenario, state)
    assert result is not None
    assert result.false_positives_injected == 1
    fp = next(h for h in result.parsed_hosts if h["host"].startswith("10.99."))
    ks = KnowledgeState()
    assert ks.update_from_parsed([fp]) >= 1


def test_belief_entropy_positive_when_unknown():
    scenario = load_scenario_by_id("tiny_office")
    state = EnvState.initial(scenario)
    assert belief_entropy(state, scenario) > 0
