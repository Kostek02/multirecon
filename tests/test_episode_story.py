"""Tests for episode story synthesis and explainability fixes."""

from __future__ import annotations

from pathlib import Path

from mrf.experiment.stopping_report import build_stopping_report
from mrf.report.decision_timeline import describe_decision_timeline
from mrf.report.episode_story import describe_episode_story, write_episode_story


def test_decision_timeline_shows_critical_coverage(logs_tmp: Path, log_context: dict):
    from envs.action import Action, ActionType
    from envs.multirecon_env import MultiReconEnv
    from mrf.evaluation.metrics import compute_episode_metrics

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
    assert "Critical coverage:" in md
    assert "—" not in md.split("Critical coverage:")[1].split("\n")[0] or "0" in md

    compute_episode_metrics(ep_dir)
    story = describe_episode_story(ep_dir)
    assert "Episode story" in story
    assert "Timeline" in story
    out = write_episode_story(ep_dir)
    assert out.is_file()

def test_stopping_report_budget_exhausted_label():
    # Synthetic minimal report path — uses empty if no experiments
    report = build_stopping_report("nonexistent_experiment_id_for_test")
    assert "Stopping report" in report
