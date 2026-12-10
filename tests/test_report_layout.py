"""Canonical results/report + results/details layout."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.report.layout import details_campaign_root, promote_campaign_to_layout, report_root


def test_promote_campaign_writes_details_and_numbers(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    camp = repo / "results" / "demo_campaign"
    camp.mkdir(parents=True)
    (camp / "campaign_summary.json").write_text(json.dumps({"id": "demo"}), encoding="utf-8")
    (camp / "tables").mkdir()
    (camp / "tables" / "seed_metrics.csv").write_text("strategy,seed\nheuristic,1\n", encoding="utf-8")
    (camp / "reports").mkdir()
    (camp / "reports" / "hypothesis_verdicts.md").write_text("# H\n", encoding="utf-8")

    dest = promote_campaign_to_layout(camp, repo=repo)
    assert dest == details_campaign_root("demo_campaign", repo=repo)
    assert (dest / "campaign_summary.json").is_file()
    assert (dest / "seed_metrics.csv").is_file()
    assert (dest / "reports" / "hypothesis_verdicts.md").is_file()
    numbers = report_root(repo) / "NUMBERS.md"
    assert numbers.is_file()
    assert "demo_campaign" in numbers.read_text(encoding="utf-8")


def test_promote_builds_seed_metrics_from_episode_metrics(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    camp = repo / "results" / "demo_from_eps"
    ep = camp / "episodes" / "ep_demo"
    ep.mkdir(parents=True)
    (camp / "campaign_summary.json").write_text(json.dumps({"id": "demo_from_eps"}), encoding="utf-8")
    (ep / "metrics.json").write_text(
        json.dumps(
            {
                "strategy": "heuristic",
                "seed": 1,
                "episode_id": "ep_demo",
                "scenario_id": "tiny_office",
                "coverage": {"critical": 1.0, "host": 1.0, "service": 1.0},
                "cost": {"step_count": 5, "scan_count": 3},
                "stopping": {"regret_vs_oracle_steps": 0, "steps_after_critical": 1},
                "information": {"info_gain_per_cost": 1.2},
            }
        ),
        encoding="utf-8",
    )

    dest = promote_campaign_to_layout(camp, repo=repo)
    assert (dest / "seed_metrics.csv").is_file()
    text = (dest / "seed_metrics.csv").read_text(encoding="utf-8")
    assert "heuristic" in text
    assert "critical_coverage" in text
