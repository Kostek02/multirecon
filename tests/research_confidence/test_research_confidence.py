"""Research confidence regression tests."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mrf.experiment.explanation import describe_episode_explanation
from mrf.logging.provenance import file_sha256
from mrf.logging.schema import EVENT_STEP_COMPLETED, SCHEMA_VERSION
from mrf.strategy import get_strategy, run_episode

_REPO = Path(__file__).resolve().parents[2]
_CHECKPOINT = _REPO / "tests/fixtures/checkpoints/small_office_qlearning.json"
_PROTOCOL = _REPO / "experiments/protocols/confirmatory_v1_0_1.yaml"


@pytest.mark.research_confidence
@pytest.mark.parametrize(
    "strategy_name",
    ["no_recon", "heuristic"],
)
def test_decision_trace_logged(strategy_name, logs_tmp):
    result = run_episode(
        get_strategy(strategy_name),
        scenario_id="tiny_office",
        logs_root=logs_tmp / strategy_name,
        seed=1,
        write_narrative=False,
    )
    episode_dir = Path(result.metadata["episode_dir"])
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]
    steps = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]
    assert steps
    for event in steps:
        trace = event.get("payload", {}).get("decision_trace")
        assert trace is not None
        assert "strategy" in trace


@pytest.mark.research_confidence
def test_frozen_checkpoint_sha_matches_protocol():
    import yaml

    protocol = yaml.safe_load(_PROTOCOL.read_text(encoding="utf-8"))["protocol"]
    expected = protocol["frozen_artefacts"]["checkpoint"]["sha256"]
    actual = file_sha256(_CHECKPOINT)
    assert actual == expected


@pytest.mark.research_confidence
def test_episode_explanation_brief_non_empty(logs_tmp):
    result = run_episode(
        get_strategy("heuristic"),
        scenario_id="tiny_office",
        logs_root=logs_tmp / "heuristic",
        seed=1,
        write_narrative=False,
    )
    text = describe_episode_explanation(result.metadata["episode_dir"])
    assert "Episode explanation" in text
    assert "Stopping" in text


@pytest.mark.research_confidence
def test_schema_version_is_2_0():
    assert SCHEMA_VERSION == "2.0"


@pytest.mark.research_confidence
def test_micro_scenarios_validate():
    from mrf.benchmark.validate import validate_benchmark
    from mrf.config import load_scenario_by_id

    for sid in ("pivot_ambiguity", "scan_tradeoff", "stopping_voi"):
        result = validate_benchmark(load_scenario_by_id(sid))
        assert result.passed, f"{sid} validation failed: {[e.code for e in result.errors]}"
