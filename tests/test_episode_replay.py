"""Tests for episode replay via replay.json and ReplayScanBackend."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from envs import episode
from envs.action import Action, ActionType
from envs.multirecon_env import MultiReconEnv
from envs.state import EnvState
from mrf.config import load_scenario_by_id
from mrf.executor.replay_backend import ReplayScanBackend
from mrf.logging.coverage import compute_coverage
from mrf.logging.schema import EVENT_EPISODE_FINISHED


@pytest.mark.parametrize("scenario_id", ["tiny_office"])
@pytest.mark.persist_logs
def test_replay_round_trip_matches_episode_finished(
    logs_tmp: Path, log_context: dict, scenario_id: str
):
    if scenario_id == "tiny_office":
        actions = [
            Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
            Action(type=ActionType.PIVOT, target_host="jump01"),
            Action(type=ActionType.STOP),
        ]
    else:
        actions = [
            Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
            Action(type=ActionType.PIVOT, target_host="jump01"),
            Action(type=ActionType.SERVICE_SCAN, target_subnet="user_lan"),
            Action(type=ActionType.PIVOT, target_host="files01"),
            Action(type=ActionType.SERVICE_SCAN, target_subnet="server_lan"),
            Action(type=ActionType.STOP),
        ]

    seed = 7 if scenario_id == "tiny_office" else 8
    env = MultiReconEnv(
        scenario_id=scenario_id,
        logs_root=logs_tmp,
        strategy="heuristic",
        seed=seed,
        **log_context,
    )
    env.reset()

    for action in actions:
        env.step(action)

    episode_dir = env._logger.episode_dir
    replay_doc = json.loads((episode_dir / "replay.json").read_text())
    events = [
        json.loads(line) for line in (episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    finished = next(e for e in events if e["event_type"] == EVENT_EPISODE_FINISHED)

    env.close()

    scenario = load_scenario_by_id(scenario_id)
    replay_state = EnvState.initial(scenario)
    replay_backend = ReplayScanBackend(episode_dir, replay_doc["steps"])

    for entry in replay_doc["steps"]:
        action_data = entry["action"]
        action = Action(
            type=ActionType(action_data["type"]),
            target_subnet=action_data.get("target_subnet"),
            target_host=action_data.get("target_host"),
        )
        replay_backend.begin_step(int(entry["step"]))
        episode.step(
            action,
            state=replay_state,
            scenario=scenario,
            scan_backend=replay_backend,
        )

    assert sorted(finished["payload"]["discovered_host_ids"]) == sorted(
        _discovered_host_ids(replay_state, scenario)
    )
    final_coverage = compute_coverage(
        replay_state.knowledge,
        replay_state.reachability,
        scenario,
    )
    assert final_coverage == finished["payload"]["final_coverage"]


def _discovered_host_ids(state: EnvState, scenario) -> list[str]:
    ids = []
    for ip in state.knowledge.discovered_hosts:
        host = scenario.hosts_by_ip.get(ip)
        if host:
            ids.append(host.id)
    return sorted(ids)
