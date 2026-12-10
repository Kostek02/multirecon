"""Decision timeline writer tests."""

from __future__ import annotations

from pathlib import Path

from mrf.report.decision_timeline import describe_decision_timeline, write_decision_timeline


def test_decision_timeline_from_fixture_episode(logs_tmp: Path, log_context: dict):
    from envs.action import Action, ActionType
    from envs.multirecon_env import MultiReconEnv

    env = MultiReconEnv(
        scenario_id="tiny_office",
        logs_root=logs_tmp,
        strategy="heuristic",
        seed=1,
        **log_context,
    )
    env.reset()
    env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
    env.step(Action(type=ActionType.STOP))
    ep_dir = env._logger.episode_dir
    env.close()

    md = describe_decision_timeline(ep_dir)
    assert "Decision timeline" in md
    assert "Step 1" in md
    assert "service_scan" in md

    out = write_decision_timeline(ep_dir)
    assert out.is_file()
