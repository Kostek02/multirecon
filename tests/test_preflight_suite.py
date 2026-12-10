"""Unit tests for campaign PreflightSuite."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest

from mrf.campaign.config import CampaignConfig, load_campaign_config
from mrf.campaign.context import CampaignContext
from mrf.campaign.preflight import PreflightSuite

_REPO = Path(__file__).resolve().parents[1]
_SMOKE = _REPO / "experiments" / "campaigns" / "smoke" / "tiny_office_smoke.yaml"


def _ctx(tmp_path: Path, config: CampaignConfig | None = None) -> CampaignContext:
    cfg = config or load_campaign_config(_SMOKE)
    return CampaignContext.from_config(cfg, output_override=tmp_path / "results" / cfg.id)


def test_preflight_python_version(tmp_path: Path):
    report = PreflightSuite().run(_ctx(tmp_path))
    names = {c.check for c in report.errors + report.warnings + report.info}
    assert "PythonVersion" in names or report.checks_run >= 5


def test_preflight_scenario_exists(tmp_path: Path):
    report = PreflightSuite().run(_ctx(tmp_path))
    assert all(c.check != "ScenarioExists" or c.passed for c in report.errors)


def test_preflight_strategies_registered(tmp_path: Path):
    report = PreflightSuite().run(_ctx(tmp_path))
    assert all(c.check != "StrategyRegistered" or c.passed for c in report.errors)


def test_preflight_checkpoints_exist(tmp_path: Path):
    report = PreflightSuite().run(_ctx(tmp_path))
    assert all(c.check != "CheckpointExists" or c.passed for c in report.errors)


def test_preflight_benchmark_tier_a(tmp_path: Path):
    report = PreflightSuite().run(_ctx(tmp_path))
    assert all(c.check != "BenchmarkTierA" or c.passed for c in report.errors)


def test_preflight_output_writable(tmp_path: Path):
    report = PreflightSuite().run(_ctx(tmp_path))
    assert all(c.check != "OutputDirWritable" or c.passed for c in report.errors)


def test_preflight_collision_detected(tmp_path: Path):
    ctx = _ctx(tmp_path)
    ctx.output_root.mkdir(parents=True)
    state = {"status": "completed", "campaign_id": ctx.config.id}
    (ctx.output_root / ".campaign_state.json").write_text(
        __import__("json").dumps(state), encoding="utf-8"
    )
    report = PreflightSuite().run(ctx)
    collision = [c for c in report.errors if c.check == "CampaignIdCollision"]
    assert collision and not collision[0].passed


def test_preflight_missing_checkpoint(tmp_path: Path):
    cfg = load_campaign_config(_SMOKE)
    strategies = []
    for spec in cfg.strategies:
        if spec.strategy == "q_learning":
            from mrf.experiment.config import StrategyRunSpec

            strategies.append(
                StrategyRunSpec(
                    strategy=spec.strategy,
                    seeds=spec.seeds,
                    scripted=spec.scripted,
                    checkpoint=tmp_path / "missing_checkpoint.json",
                )
            )
        else:
            strategies.append(spec)
    bad_cfg = replace(cfg, strategies=tuple(strategies), training=None)
    report = PreflightSuite().run(_ctx(tmp_path, bad_cfg))
    chk = [c for c in report.errors if c.check == "CheckpointExists"]
    assert chk and not chk[0].passed


def test_preflight_confirmatory_protocol(tmp_path: Path):
    cfg = load_campaign_config(
        _REPO / "experiments" / "dissertation" / "EXP01_Reconnaissance_Foundations" / "campaign.yaml"
    )
    report = PreflightSuite().run(_ctx(tmp_path, cfg))
    assert all(c.check != "ProtocolConformance" or c.passed for c in report.errors)


def test_preflight_suite_report_shape(tmp_path: Path):
    report = PreflightSuite().run(_ctx(tmp_path))
    payload = report.to_dict()
    assert "passed" in payload
    assert payload["checks_run"] >= 10
