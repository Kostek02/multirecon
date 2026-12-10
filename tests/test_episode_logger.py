"""Tests for EpisodeLogger."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from envs.action import Action, ActionType
from envs.state import EnvState
from envs.types import StepResult
from envs.reward import RewardBreakdown
from mrf.config import load_scenario
from mrf.executor.scan_backend import OfflineFixtureBackend, ScanResult
from mrf.logging.episode_logger import EpisodeLogger
from mrf.logging.schema import (
    EVENT_EPISODE_FINISHED,
    EVENT_EPISODE_STARTED,
    EVENT_STEP_COMPLETED,
)

FIXTURE_DIR = Path(__file__).resolve().parents[1] / "scenarios" / "tiny_office" / "fixtures"


def test_episode_directory_layout(logs_tmp: Path):
    scenario = load_scenario()
    logger = EpisodeLogger(logs_tmp, scenario, strategy="heuristic", seed=42)
    state = EnvState.initial(scenario)
    logger.start_episode(state)
    logger.close()

    assert logger.episode_dir.is_dir()
    assert (logger.episode_dir / "manifest.json").is_file()
    assert (logger.episode_dir / "events.jsonl").is_file()
    assert (logger.episode_dir / "scans").is_dir()


def test_events_jsonl_lifecycle(logs_tmp: Path):
    scenario = load_scenario()
    backend = OfflineFixtureBackend()
    logger = EpisodeLogger(logs_tmp, scenario, strategy="heuristic", seed=1)
    state = EnvState.initial(scenario)
    logger.start_episode(state)

    before = state
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    scan_result = backend.scan(action, scenario, state)
    assert scan_result is not None
    state.knowledge.update_from_parsed(scan_result.parsed_hosts)
    state.budget_remaining -= action.cost(scenario)
    state.steps += 1
    state.total_reward += 10.0

    result = StepResult(
        action=action,
        observation=[0, 0, 0, 3, 4, 1],
        reward=10.0,
        reward_breakdown=RewardBreakdown(15.0, 3.0, 0.0, 0.0, 12.0),
        terminated=False,
        truncated=False,
        metadata={"invalid": False, "blocked": False},
    )
    logger.log_step(before, result, state, scan_result=scan_result)
    logger.finish_episode(state, terminated=True, truncated=False, termination_reason="stop")
    logger.close()

    events = [
        json.loads(line) for line in (logger.episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    types = [e["event_type"] for e in events]
    assert types[0] == EVENT_EPISODE_STARTED
    assert EVENT_STEP_COMPLETED in types
    assert types[-1] == EVENT_EPISODE_FINISHED


def test_step_completed_includes_decision_context(logs_tmp: Path):
    scenario = load_scenario()
    backend = OfflineFixtureBackend()
    logger = EpisodeLogger(logs_tmp, scenario, strategy="heuristic", seed=2)
    state = EnvState.initial(scenario)
    logger.start_episode(state)

    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    scan_result = backend.scan(action, scenario, state)
    assert scan_result is not None
    before = state
    state.knowledge.update_from_parsed(scan_result.parsed_hosts)
    state.budget_remaining -= action.cost(scenario)
    state.steps += 1

    result = StepResult(
        action=action,
        observation=[0, 0, 0, 3, 4, 1],
        reward=1.0,
        reward_breakdown=RewardBreakdown(1.0, 0.0, 0.0, 0.0, 1.0),
        terminated=False,
        truncated=False,
        metadata={"invalid": False, "blocked": False},
    )
    logger.log_step(before, result, state, scan_result=scan_result)
    logger.close()

    step_event = next(
        json.loads(line)
        for line in (logger.episode_dir / "events.jsonl").read_text().strip().splitlines()
        if json.loads(line)["event_type"] == EVENT_STEP_COMPLETED
    )
    ctx = step_event["payload"]["decision_context"]
    assert ctx["valid_action_count"] >= 1
    assert "coverage_before" in ctx
    assert "host" in ctx["coverage_before"]


def test_manifest_contains_strategy_and_provenance(logs_tmp: Path):
    scenario = load_scenario()
    logger = EpisodeLogger(logs_tmp, scenario, strategy="heuristic", seed=99)
    state = EnvState.initial(scenario)
    logger.start_episode(state)
    logger.close()

    manifest = json.loads((logger.episode_dir / "manifest.json").read_text())
    assert manifest["strategy"] == "heuristic"
    assert manifest["seed"] == 99
    assert manifest["scenario_sha256"]
    assert "provenance" in manifest
    assert manifest["provenance"]["mrf_version"]


def test_scan_xml_copied_to_scans(logs_tmp: Path):
    scenario = load_scenario()
    backend = OfflineFixtureBackend()
    logger = EpisodeLogger(logs_tmp, scenario)
    state = EnvState.initial(scenario)
    logger.start_episode(state)

    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    scan_result = backend.scan(action, scenario, state)
    before = EnvState.initial(scenario)
    state.knowledge.update_from_parsed(scan_result.parsed_hosts)
    result = StepResult(
        action=action,
        observation=[0, 0, 0, 1, 1, 1],
        reward=1.0,
        reward_breakdown=RewardBreakdown(1.0, 0.0, 0.0, 0.0, 1.0),
        terminated=False,
        truncated=False,
        metadata={"invalid": False, "blocked": False},
    )
    logger.log_step(before, result, state, scan_result=scan_result)
    logger.close()

    xml_files = list((logger.episode_dir / "scans").glob("step_*.xml"))
    assert len(xml_files) == 1

    events = [
        json.loads(line) for line in (logger.episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    step = next(e for e in events if e["event_type"] == EVENT_STEP_COMPLETED)
    payload = step["payload"]
    assert "action" in payload
    assert "knowledge_delta" in payload
    assert "coverage" in payload
    discovered = payload["cumulative"]["discovered_host_ids"]
    assert "web01" in discovered
    assert "jump01" in discovered
    assert "printer01" in discovered


def test_episode_finished_aggregates(logs_tmp: Path):
    scenario = load_scenario()
    logger = EpisodeLogger(logs_tmp, scenario)
    state = EnvState.initial(scenario)
    logger.start_episode(state)
    logger.finish_episode(state, terminated=True, truncated=False, termination_reason="stop")
    logger.close()

    events = [
        json.loads(line) for line in (logger.episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    finished = events[-1]["payload"]
    assert finished["termination_reason"] == "stop"
    assert "final_coverage" in finished
    assert "replay_path" in finished
    assert (logger.episode_dir / "replay.json").is_file()
