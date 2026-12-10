"""Tests for MultiReconEnv, scan backend, and episode logging."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from envs.action import Action, ActionType
from envs.multirecon_env import MultiReconEnv
from envs.parser import parse_nmap_xml
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import load_scenario
from mrf.executor.scan_backend import OfflineFixtureBackend, ScanResult
from mrf.logging.paths import RUN_CONTEXT_TEST
from mrf.logging.schema import EVENT_EPISODE_FINISHED, EVENT_EPISODE_STARTED, EVENT_STEP_COMPLETED

FIXTURE_DIR = Path(__file__).resolve().parents[1] / "scenarios" / "tiny_office" / "fixtures"
TINY_OFFICE_DMZ = FIXTURE_DIR / "tiny_office_dmz_scan.xml"
TINY_OFFICE_INTERNAL = FIXTURE_DIR / "tiny_office_internal_scan.xml"


def test_step_result_fields(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, log_runs=False)
    result = env.reset()
    assert isinstance(result, StepResult)
    assert result.action is None
    assert isinstance(result.observation, list)
    assert result.reward == 0.0
    assert result.terminated is False
    assert result.truncated is False
    assert "phase" in result.metadata
    env.close()


def test_reset_initial_observation():
    env = MultiReconEnv(log_runs=False)
    result = env.reset()
    assert len(result.observation) == 6
    assert result.observation[3] == 0
    assert result.observation[5] == 1
    env.close()


def test_step_service_scan_via_backend(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, log_runs=True, seed=1)
    env.reset()
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    result = env.step(action)

    assert result.metadata["blocked"] is False
    assert result.metadata["invalid"] is False
    assert result.reward_breakdown.information > 0
    assert result.metadata["hosts"], "expected at least one host from dmz service scan"
    assert result.metadata.get("scan_xml_path") is not None
    env.close()


def test_step_stop_terminates(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp)
    env.reset()
    result = env.step(Action(type=ActionType.STOP))
    assert result.terminated is True
    assert result.truncated is False
    env.close()


def test_budget_exhaustion_terminates(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, log_runs=False)
    env.reset()
    last = None
    for _ in range(50):
        last = env.step(Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz"))
        if last.terminated:
            break
    assert last is not None
    assert last.terminated is True
    assert env.state is not None
    assert env.state.budget_remaining == 0
    env.close()


def test_invalid_action_no_budget_change(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, log_runs=False)
    env.reset()
    assert env.state is not None
    budget_before = env.state.budget_remaining
    result = env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="internal"))
    assert result.metadata["invalid"] is True
    assert result.reward == 0.0
    assert env.state.budget_remaining == budget_before
    env.close()


def test_episode_logger_creates_episode_directory(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp)
    env.reset()
    env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
    env.step(Action(type=ActionType.STOP))

    assert env._logger is not None
    episode_dir = env._logger.episode_dir
    assert episode_dir.is_dir()
    assert (episode_dir / "manifest.json").is_file()
    assert (episode_dir / "events.jsonl").is_file()
    assert (episode_dir / "replay.json").is_file()
    assert (episode_dir / "scans").is_dir()
    assert list((episode_dir / "scans").glob("step_*.xml"))
    env.close()


def test_logged_nmap_reparse_matches_knowledge(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, seed=1)
    env.reset()
    env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
    env.step(Action(type=ActionType.STOP))

    episode_dir = env._logger.episode_dir
    xml_files = list((episode_dir / "scans").glob("step_*.xml"))
    assert len(xml_files) == 1

    parsed = parse_nmap_xml(xml_files[0])
    replay_state = EnvState.initial(env.scenario)
    replay_state.knowledge.update_from_parsed(parsed)
    # Logged XML may include hosts filtered out of agent knowledge on this step;
    # every host the agent recorded must still reparse from the artefact.
    for ip, info in env.state.knowledge.discovered_hosts.items():
        assert ip in replay_state.knowledge.discovered_hosts
        assert replay_state.knowledge.discovered_hosts[ip] == info
    env.close()


def test_offline_fixture_backend_loads_tiny_office():
    backend = OfflineFixtureBackend()
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    result = backend.scan(action, scenario, state)

    assert isinstance(result, ScanResult)
    assert result.xml_path == TINY_OFFICE_DMZ
    assert len(result.parsed_hosts) >= 1
    assert result.raw_xml is not None
    assert result.fixture_id == "tiny_office_dmz_scan.xml"
    assert result.backend_mode == "offline_fixture"


def test_offline_fixture_backend_internal_subnet_finds_db01():
    backend = OfflineFixtureBackend()
    scenario = load_scenario()
    state = EnvState.initial(scenario)
    state.reachability.execute_pivot("jump01", scenario.pivot_targets_for("jump01"))
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="internal")
    result = backend.scan(action, scenario, state)

    assert result is not None
    assert result.xml_path == TINY_OFFICE_INTERNAL
    assert any(h["host"] == "10.10.2.20" for h in result.parsed_hosts)
    assert any("mysql" in h.get("services", []) for h in result.parsed_hosts)


def test_pivot_then_internal_scan_discovers_db01(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, log_runs=False, seed=1)
    env.reset()
    env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
    env.step(Action(type=ActionType.PIVOT, target_host="jump01"))
    result = env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="internal"))

    assert result.metadata["blocked"] is False
    assert "10.10.2.20" in result.metadata["hosts"]
    assert env.state is not None
    assert "mysql" in env.state.knowledge.discovered_services.get("10.10.2.20", set())
    env.close()


@pytest.mark.persist_logs
def test_multi_step_offline_episode(logs_tmp: Path, log_context: dict):
    env = MultiReconEnv(logs_root=logs_tmp, **log_context)
    env.reset()

    actions = [
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz"),
        Action(type=ActionType.PIVOT, target_host="jump01"),
        Action(type=ActionType.HOST_DISCOVERY, target_subnet="internal"),
        Action(type=ActionType.SERVICE_SCAN, target_subnet="internal"),
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        Action(type=ActionType.SUBNET_DISCOVERY, target_subnet="dmz"),
        Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz"),
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz"),
        Action(type=ActionType.STOP),
    ]

    results = []
    for action in actions:
        results.append(env.step(action))
        if results[-1].terminated:
            break

    assert len(results) >= 10
    assert results[-1].terminated is True
    assert env.state is not None
    assert env.state.steps >= 10

    events = [
        json.loads(line)
        for line in (env._logger.episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    finished = next(e for e in events if e["event_type"] == EVENT_EPISODE_FINISHED)
    assert finished["payload"]["step_count"] >= 10
    env.close()


def test_strategy_in_manifest(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, strategy="heuristic", seed=42)
    env.reset()
    env.step(Action(type=ActionType.STOP))

    manifest = json.loads((env._logger.episode_dir / "manifest.json").read_text())
    assert manifest["strategy"] == "heuristic"
    assert manifest["seed"] == 42
    env.close()


def test_events_contain_step_completed(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp)
    env.reset()
    env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
    env.step(Action(type=ActionType.STOP))

    events = [
        json.loads(line)
        for line in (env._logger.episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    types = [e["event_type"] for e in events]
    assert types[0] == EVENT_EPISODE_STARTED
    assert EVENT_STEP_COMPLETED in types
    assert types[-1] == EVENT_EPISODE_FINISHED

    step_event = next(e for e in events if e["event_type"] == EVENT_STEP_COMPLETED)
    assert "coverage" in step_event["payload"]
    assert "knowledge_delta" in step_event["payload"]
    assert "reward" in step_event["payload"]
    env.close()


@pytest.mark.persist_logs
def test_persisted_logs_have_test_annotations(logs_tmp: Path, log_context: dict):
    env = MultiReconEnv(
        logs_root=logs_tmp,
        strategy="heuristic",
        seed=1,
        **log_context,
    )
    env.reset()
    env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
    env.step(Action(type=ActionType.STOP))

    manifest = json.loads((env._logger.episode_dir / "manifest.json").read_text())
    assert manifest["run_context"] == "test"
    assert manifest["annotations"]["source"] == "pytest"
    assert "test_node_id" in manifest["annotations"]

    events = [
        json.loads(line)
        for line in (env._logger.episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    assert all(e["run_context"] == RUN_CONTEXT_TEST for e in events)
    assert str(logs_tmp).endswith("logs/tests/episodes")
    env.close()


def test_close_prevents_step(logs_tmp: Path):
    env = MultiReconEnv(logs_root=logs_tmp, log_runs=False)
    env.reset()
    env.close()
    with pytest.raises(RuntimeError, match="closed"):
        env.step(Action(type=ActionType.STOP))
