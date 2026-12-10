"""Tests for automated hypothesis verdicts (WP8)."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.report.hypothesis_results import build_hypothesis_verdicts_md, evaluate_hypothesis


def test_h1_pass_when_no_recon_floor(tmp_path: Path) -> None:
    campaign = tmp_path / "test_campaign"
    campaign.mkdir()
    (campaign / "campaign_summary.json").write_text(
        json.dumps(
            {
                "strategies": {
                    "no_recon": {"coverage": {"critical_mean": 0.0}},
                    "heuristic": {"coverage": {"critical_mean": 1.0}},
                }
            }
        ),
        encoding="utf-8",
    )
    result = evaluate_hypothesis("H1", campaign)
    assert result["verdict"] == "pass"


def test_verdicts_md_generated(tmp_path: Path) -> None:
    campaign = tmp_path / "test_campaign"
    campaign.mkdir()
    (campaign / "campaign_summary.json").write_text(
        json.dumps({"strategies": {"no_recon": {"coverage": {"critical_mean": 0}}}}),
        encoding="utf-8",
    )
    md = build_hypothesis_verdicts_md(campaign)
    assert "H1" in md
    assert "Verdict" in md


def test_h2_missing_without_efficiency_analysis(tmp_path: Path) -> None:
    campaign = tmp_path / "test_campaign"
    campaign.mkdir()
    (campaign / "campaign_summary.json").write_text(
        json.dumps({"strategies": {"heuristic": {"coverage": {"critical_mean": 1.0}}}}),
        encoding="utf-8",
    )
    # Coverage analysis alone must not rescue H2.
    (campaign / "analysis_critical_coverage.json").write_text(
        json.dumps(
            {
                "pairwise_mann_whitney": [
                    {
                        "left": "heuristic",
                        "right": "dqn",
                        "cliffs_delta": 0.5,
                        "significant": True,
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    result = evaluate_hypothesis("H2", campaign)
    assert result["verdict"] == "missing"


def test_h7_missing_without_inferential_file(tmp_path: Path) -> None:
    campaign = tmp_path / "test_campaign"
    campaign.mkdir()
    (campaign / "campaign_summary.json").write_text(
        json.dumps(
            {
                "strategies": {
                    "heuristic": {"coverage": {"critical_mean": 1.0}},
                    "dqn": {"coverage": {"critical_mean": 0.5}},
                }
            }
        ),
        encoding="utf-8",
    )
    result = evaluate_hypothesis("H7", campaign)
    assert result["verdict"] == "missing"
    assert "coverage means alone" in result["rationale"]


def test_h5_overscan_is_support(tmp_path: Path) -> None:
    campaign = tmp_path / "test_campaign"
    campaign.mkdir()
    (campaign / "campaign_summary.json").write_text(
        json.dumps(
            {
                "strategies": {
                    "heuristic": {"stopping": {"steps_after_critical_mean": 5.0}},
                    "dqn": {"stopping": {"steps_after_critical_mean": 1.0}},
                }
            }
        ),
        encoding="utf-8",
    )
    (campaign / "analysis_steps_after_critical.json").write_text(
        json.dumps(
            {
                "pairwise_mann_whitney": [
                    {
                        "left": "heuristic",
                        "right": "dqn",
                        "cliffs_delta": 0.6,
                        "significant": True,
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    result = evaluate_hypothesis("H5", campaign)
    assert result["verdict"] == "pass"
    assert "over-scan" in result["rationale"]
