"""Ensure dissertation experiment layout and confirmatory protocols exist."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_dissertation_manifest_and_exp01_exist():
    assert (REPO_ROOT / "experiments" / "dissertation" / "manifest.json").is_file()
    assert (
        REPO_ROOT / "experiments" / "dissertation" / "EXP01_Reconnaissance_Foundations" / "campaign.yaml"
    ).is_file()


def test_smoke_campaign_exists():
    assert (REPO_ROOT / "experiments" / "campaigns" / "smoke" / "tiny_office_smoke.yaml").is_file()


def test_live_protocol_is_v2():
    v2 = REPO_ROOT / "experiments" / "protocols" / "confirmatory_v2_0_0.yaml"
    v1 = REPO_ROOT / "experiments" / "protocols" / "confirmatory_v1_0_1.yaml"
    assert v2.is_file()
    assert "FROZEN LEGACY" in v1.read_text(encoding="utf-8")
