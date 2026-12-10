"""Tests for LEC failure classifier."""

from __future__ import annotations

from mrf.analysis.failure import _classify_episode, _detect_action_loop


def test_detect_action_loop() -> None:
    seq = ["a", "b", "a", "b", "a", "b"]
    assert _detect_action_loop(seq)


def test_premature_stop_classification() -> None:
    metrics = {
        "episode_id": "ep1",
        "strategy": "heuristic",
        "coverage": {"critical": 0.0},
        "stopping": {"voluntary_stop": True},
        "behaviour": {},
    }
    findings = _classify_episode(metrics, [])
    modes = {f.failure_mode for f in findings}
    assert "premature_stop" in modes
