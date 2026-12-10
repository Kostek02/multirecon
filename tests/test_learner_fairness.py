"""Tests for LEC learner fairness contract."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from mrf.campaign.config import load_campaign_config
from mrf.campaign.fairness import validate_learner_fairness


@pytest.fixture
def lec_pilot_config(tmp_path: Path) -> Path:
    cfg = {
        "campaign_schema": "1.0",
        "research": {"variables": ["learner"]},
        "campaign": {
            "id": "lec_tiny_office_obs_v1_pilot_v1",
            "scenario_id": "tiny_office",
            "observation_encoder": "obs_v1",
            "backends": ["offline_fixture"],
            "repeat": 1,
            "strategies": [
                {"strategy": "heuristic", "seeds": [1]},
                {
                    "strategy": "q_learning",
                    "checkpoint": "tests/fixtures/checkpoints/tiny_office_qlearning.json",
                    "seeds": [1],
                },
            ],
        },
    }
    path = tmp_path / "campaign.yaml"
    path.write_text(yaml.dump(cfg), encoding="utf-8")
    return path


def test_fairness_passes_matched_encoder(lec_pilot_config: Path) -> None:
    config = load_campaign_config(lec_pilot_config)
    report = validate_learner_fairness(config)
    assert report.passed
    assert not report.violations


def test_fairness_fails_encoder_mismatch(tmp_path: Path) -> None:
    cfg = {
        "campaign_schema": "1.0",
        "research": {"variables": ["learner"]},
        "campaign": {
            "id": "bad_iv",
            "scenario_id": "tiny_office",
            "observation_encoder": "obs_v2",
            "backends": ["offline_fixture"],
            "strategies": [
                {
                    "strategy": "q_learning",
                    "checkpoint": "tests/fixtures/checkpoints/tiny_office_qlearning.json",
                    "seeds": [1],
                },
                {
                    "strategy": "dqn",
                    "checkpoint": "tests/fixtures/checkpoints/tiny_office_dqn.json",
                    "seeds": [1],
                },
            ],
        },
    }
    path = tmp_path / "bad.yaml"
    path.write_text(yaml.dump(cfg), encoding="utf-8")
    config = load_campaign_config(path)
    report = validate_learner_fairness(config)
    assert not report.passed
    codes = {v.code for v in report.violations}
    assert "learner_encoder_mismatch" in codes or "checkpoint_encoder_drift" in codes

