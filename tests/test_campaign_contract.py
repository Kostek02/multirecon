"""Campaign contract validation tests."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mrf.campaign.runner import CampaignRunner, CampaignRunnerOptions


@pytest.mark.slow
def test_campaign_contract_report(tmp_path, monkeypatch):
    import mrf.logging.paths as paths

    logs_root = tmp_path / "logs" / "experiments"
    logs_root.mkdir(parents=True)
    monkeypatch.setattr(paths, "experiments_root", lambda: logs_root)
    monkeypatch.setattr(paths, "experiment_dir", lambda eid: logs_root / eid)
    monkeypatch.setattr(paths, "experiment_episodes_dir", lambda eid: logs_root / eid / "episodes")

    results_root = tmp_path / "results"
    path = Path(__file__).parent / "fixtures" / "experiments" / "tiny_office_campaign_test.yaml"
    result = CampaignRunner().run(
        path,
        CampaignRunnerOptions(
            output_dir=results_root,
            skip_validate=True,
            skip_figures=True,
            skip_narratives=True,
            skip_repro=True,
            partial_ok=True,
        ),
    )
    assert result.exit_code == 0
    report_path = results_root / "tiny_office_campaign_test" / "campaign_trace" / "contract_report.json"
    assert report_path.is_file()
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert "passed" in report
    assert "required_met" in report
    assert report["required_met"] <= report["required_total"]
