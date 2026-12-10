"""Tests for stochastic observation model (v2)."""

from __future__ import annotations

from envs.action import Action, ActionType
from envs.state import EnvState
from mrf.config import load_scenario_by_id
from mrf.executor.scan_backend import OfflineFixtureBackend, StochasticFixtureBackend
from mrf.scenario.schema import ObservationModel


def _initial_state(scenario) -> EnvState:
    return EnvState.initial(scenario)


def test_stochastic_backend_differs_across_seeds():
    scenario = load_scenario_by_id("stopping_voi")
    assert scenario.observation_model.enabled
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    state = _initial_state(scenario)
    results_a = StochasticFixtureBackend(seed=1).scan(action, scenario, state)
    results_b = StochasticFixtureBackend(seed=2).scan(action, scenario, state)
    assert results_a is not None and results_b is not None
    hosts_a = {h.get("ip") for h in results_a.parsed_hosts}
    hosts_b = {h.get("ip") for h in results_b.parsed_hosts}
    assert results_a.stochastic_applied
    assert hosts_a != hosts_b or results_a.detections_suppressed != results_b.detections_suppressed


def test_deterministic_backend_unchanged():
    scenario = load_scenario_by_id("tiny_office")
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    state = _initial_state(scenario)
    a = OfflineFixtureBackend().scan(action, scenario, state)
    b = OfflineFixtureBackend().scan(action, scenario, state)
    assert a is not None and b is not None
    assert len(a.parsed_hosts) == len(b.parsed_hosts)


def test_observation_model_defaults():
    m = ObservationModel()
    assert not m.enabled
    assert m.detection_p == 1.0
