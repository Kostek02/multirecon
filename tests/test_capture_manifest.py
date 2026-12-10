"""Tests for mrf-benchmark capture-fixtures manifest writing."""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from mrf.benchmark.capture import capture_fixtures
from mrf.config import load_scenario_by_id

MINIMAL_XML = """<?xml version="1.0"?>
<nmaprun>
<host><status state="up"/>
<address addr="10.10.1.11" addrtype="ipv4"/>
<ports><port protocol="tcp" portid="80"><state state="open"/>
<service name="http"/></port></ports></host>
</nmaprun>
"""


def _fake_capture(_scenario, subnet: str, output_path: Path, *, action_type: str = "service_scan") -> int:
    output_path.write_text(MINIMAL_XML, encoding="utf-8")
    return 1


def test_capture_fixtures_writes_manifest_with_provenance(tmp_path: Path):
    fixtures_dir = tmp_path / "fixtures"
    fixtures_dir.mkdir()
    base = load_scenario_by_id("tiny_office")
    scenario = replace(base, fixtures_dir=fixtures_dir)

    with patch("mrf.benchmark.capture.capture_subnet_scan_xml", side_effect=_fake_capture):
        with patch("mrf.benchmark.capture.nmap_version", return_value="7.98-test"):
            captured = capture_fixtures(scenario, deploy=False)

    assert len(captured) == 6  # distinct semantics: 3 action types × 2 subnets
    manifest = json.loads((fixtures_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["scenario_id"] == "tiny_office"
    assert manifest.get("scenario_sha256")
    assert len(manifest["captures"]) == 6
    for entry in manifest["captures"]:
        assert entry.get("nmap_version") == "7.98-test"
        assert entry.get("sha256")
