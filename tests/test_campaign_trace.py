"""Campaign trace JSONL audit tests."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mrf.campaign.runner import CampaignRunner, CampaignRunnerOptions


@pytest.mark.slow
def test_campaign_trace_log(tmp_path, monkeypatch):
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
    trace_path = results_root / "tiny_office_campaign_test" / "campaign_trace" / "campaign.log"
    assert trace_path.is_file()
    lines = [ln for ln in trace_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert lines
    for line in lines:
        event = json.loads(line)
        assert "stage" in event
        assert "status" in event
