"""Offline fixture parity and coverage regression tests."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from mrf.config import load_scenario_by_id


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.mark.parametrize("scenario_id", ["tiny_office", "small_office"])
def test_fixture_files_exist_for_map(scenario_id: str) -> None:
    scenario = load_scenario_by_id(scenario_id)
    for (action_type, subnet), _filename in scenario.fixture_map.items():
        path = scenario.fixture_path(action_type, subnet)
        assert path is not None and path.is_file(), f"missing fixture: {action_type}/{subnet}"


def test_heuristic_offline_replay_deterministic(logs_tmp: Path) -> None:
    import json

    from mrf.strategy import get_strategy, run_episode

    strategy = get_strategy("heuristic")

    def _payloads(ep_dir: Path) -> list[dict]:
        lines = (ep_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        return [json.loads(line)["payload"] for line in lines if json.loads(line)["event_type"] == "StepCompleted"]

    ep1 = run_episode(
        strategy,
        scenario_id="tiny_office",
        logs_root=logs_tmp / "a",
        seed=1,
        write_narrative=False,
    )
    ep2 = run_episode(
        strategy,
        scenario_id="tiny_office",
        logs_root=logs_tmp / "b",
        seed=1,
        write_narrative=False,
    )
    assert _payloads(Path(ep1.metadata["episode_dir"])) == _payloads(Path(ep2.metadata["episode_dir"]))
