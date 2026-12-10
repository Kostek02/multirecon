"""Tests for reconnaissance strategies and episode runner."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from envs.action import Action, ActionType
from envs.types import EpisodeResult
from mrf.config import load_scenario
from mrf.logging.schema import EVENT_EPISODE_FINISHED
from mrf.strategy import get_strategy, run_episode
from strategy.base import Strategy
from strategy.human import HumanStrategy


class _ImmediateStopStrategy(Strategy):
    name = "immediate_stop"

    def select_action(self, step_result, state, scenario):
        return Action(type=ActionType.STOP)


def _finished_event(episode_dir: Path) -> dict:
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    return next(e for e in events if e["event_type"] == EVENT_EPISODE_FINISHED)


def test_runner_returns_episode_result(logs_tmp: Path):
    result = run_episode(_ImmediateStopStrategy(), logs_root=logs_tmp, log_runs=True)

    assert isinstance(result, EpisodeResult)
    assert result.run_id
    assert result.metadata["episode_dir"]
    assert result.metadata["episode_id"] == result.run_id


def test_no_recon_stops_immediately(logs_tmp: Path):
    result = run_episode(get_strategy("no_recon"), logs_root=logs_tmp)

    assert result.step_count == 1
    finished = _finished_event(Path(result.metadata["episode_dir"]))
    assert finished["payload"]["scan_count"] == 0


def test_heuristic_completes_offline_episode(logs_tmp: Path):
    result = run_episode(get_strategy("heuristic"), logs_root=logs_tmp, seed=42)

    assert result.terminated is True
    assert 3 <= result.step_count <= 8
    finished = _finished_event(Path(result.metadata["episode_dir"]))
    assert "db01" in finished["payload"]["discovered_host_ids"]
    assert finished["payload"]["pivot_count"] >= 1
    assert finished["payload"]["scan_count"] >= 2


def test_heuristic_deterministic_replay(logs_tmp: Path):
    result_a = run_episode(get_strategy("heuristic"), logs_root=logs_tmp / "a", seed=99)
    result_b = run_episode(get_strategy("heuristic"), logs_root=logs_tmp / "b", seed=99)

    replay_a = json.loads((Path(result_a.metadata["episode_dir"]) / "replay.json").read_text())
    replay_b = json.loads((Path(result_b.metadata["episode_dir"]) / "replay.json").read_text())
    assert replay_a["steps"] == replay_b["steps"]
    assert result_a.step_count == result_b.step_count


def test_heuristic_completes_small_office_offline(logs_tmp: Path):
    result = run_episode(
        get_strategy("heuristic"), scenario_id="small_office", logs_root=logs_tmp, seed=3
    )

    assert result.terminated is True
    finished = _finished_event(Path(result.metadata["episode_dir"]))
    assert "db01" in finished["payload"]["discovered_host_ids"]
    assert finished["payload"]["pivot_count"] >= 2


def test_human_with_injected_actions(logs_tmp: Path):
    actions = iter(
        [
            Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
            Action(type=ActionType.PIVOT, target_host="jump01"),
            Action(type=ActionType.STOP),
        ]
    )
    strategy = HumanStrategy(action_provider=actions)
    # Seed pins stochastic observation so jump01 is not randomly suppressed
    # (invalid pivots do not increment steps → flaky step_count without seed).
    result = run_episode(strategy, logs_root=logs_tmp, seed=0)

    assert result.terminated is True
    assert result.step_count == 3


def test_strategy_in_manifest(logs_tmp: Path):
    result = run_episode(get_strategy("heuristic"), logs_root=logs_tmp, seed=7)

    manifest = json.loads((Path(result.metadata["episode_dir"]) / "manifest.json").read_text())
    assert manifest["strategy"] == "heuristic"
    assert manifest["seed"] == 7


@pytest.mark.parametrize("strategy_name", ["no_recon", "heuristic"])
def test_all_strategies_respect_budget(logs_tmp: Path, strategy_name: str):
    scenario = load_scenario()
    result = run_episode(get_strategy(strategy_name), logs_root=logs_tmp / strategy_name)

    assert result.step_count <= scenario.action_budget + 1
