"""WP2: step_outcome block on StepCompleted events."""

import json
from pathlib import Path

from envs.multirecon_env import MultiReconEnv
from mrf.logging.schema import EVENT_STEP_COMPLETED, SCHEMA_VERSION_RCA
from mrf.strategy.registry import get_strategy
from mrf.strategy.runner import run_episode


def test_step_outcome_emitted(tmp_path):
    result = run_episode(
        get_strategy("heuristic"),
        scenario_id="tiny_office",
        logs_root=tmp_path,
        seed=1,
        backend_mode="offline_fixture",
        log_annotations={"rca_observations": True},
    )
    episode_dir = Path(result.metadata["episode_dir"])
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    manifest = json.loads((episode_dir / "manifest.json").read_text())
    assert manifest["schema_version"] == SCHEMA_VERSION_RCA == "2.0"

    steps = [e for e in events if e["event_type"] == EVENT_STEP_COMPLETED]
    assert steps
    for event in steps:
        payload = event["payload"]
        assert "step_outcome" in payload
        assert "belief_state" in payload
        outcome = payload["step_outcome"]
        assert "coverage_delta" in outcome
        assert "facts_gained" in outcome


def test_stopping_context_on_stop_step(tmp_path):
    result = run_episode(
        get_strategy("heuristic"),
        scenario_id="tiny_office",
        logs_root=tmp_path,
        seed=1,
        backend_mode="offline_fixture",
    )
    episode_dir = Path(result.metadata["episode_dir"])
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    stop_events = [
        e
        for e in events
        if e["event_type"] == EVENT_STEP_COMPLETED
        and e["payload"].get("action", {}).get("type") == "stop"
    ]
    assert len(stop_events) == 1
    ctx = stop_events[0]["payload"]["stopping_context"]
    assert "coverage_at_stop" in ctx
    assert "steps_after_critical" in ctx
