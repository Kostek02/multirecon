"""Live fixture capture for benchmark packages — writes XML + provenance manifest."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from mrf.config import Scenario
from mrf.executor.nmap import capture_subnet_scan_xml
from mrf.executor.scan_backend import SCAN_ACTION_TYPE_NAMES
from mrf.logging.provenance import file_sha256, nmap_version
from mrf.scenario.docker import ScenarioDocker

@dataclass(frozen=True)
class CaptureResult:
    subnet: str
    action_type: str
    output_file: Path
    host_count: int
    nmap_version: str


def _fixture_filename(scenario_id: str, subnet: str, action_type: str) -> str:
    if action_type == "service_scan":
        return f"{scenario_id}_{subnet}_service_scan.xml"
    return f"{scenario_id}_{subnet}_{action_type}.xml"


def _action_types_for_scenario(scenario: Scenario) -> tuple[str, ...]:
    if scenario.scan_semantics == "legacy":
        return ("service_scan",)
    return SCAN_ACTION_TYPE_NAMES


def capture_fixtures(
    scenario: Scenario,
    *,
    deploy: bool = True,
    teardown: bool = False,
) -> list[CaptureResult]:
    """Deploy range, run Nmap per scan_ranges and action type, write fixtures."""
    if scenario.fixtures_dir is None:
        raise ValueError(f"scenario {scenario.id} has no fixtures directory")

    if deploy:
        docker = ScenarioDocker(scenario)
        result = docker.reset()
        if not result.success:
            raise RuntimeError(f"deploy failed: {result.error}")

    scan_ranges = scenario.ground_truth.get("scan_ranges", {})
    nmap_ver = nmap_version()
    captured: list[CaptureResult] = []

    for subnet in sorted(scan_ranges.keys()):
        for action_type in _action_types_for_scenario(scenario):
            out_name = _fixture_filename(scenario.id, subnet, action_type)
            out_path = scenario.fixtures_dir / out_name
            tmp_path = out_path.with_suffix(".tmp.xml")

            host_count = capture_subnet_scan_xml(
                scenario, subnet, tmp_path, action_type=action_type
            )
            tmp_path.replace(out_path)
            captured.append(
                CaptureResult(
                    subnet=subnet,
                    action_type=action_type,
                    output_file=out_path,
                    host_count=host_count,
                    nmap_version=nmap_ver,
                )
            )

    _write_manifest(scenario, captured, nmap_ver)

    if teardown:
        ScenarioDocker(scenario).down()

    return captured


def _write_manifest(scenario: Scenario, captured: list[CaptureResult], nmap_version: str) -> None:
    assert scenario.fixtures_dir is not None
    manifest_path = scenario.fixtures_dir / "manifest.json"
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    captures = []
    for result in captured:
        captures.append(
            {
                "file": result.output_file.name,
                "subnet": result.subnet,
                "action_type": result.action_type,
                "scan_range": scenario.ground_truth.get("scan_ranges", {}).get(result.subnet),
                "captured_at": now,
                "nmap_version": nmap_version,
                "sha256": file_sha256(result.output_file),
                "host_count": result.host_count,
            }
        )

    payload = {
        "scenario_id": scenario.id,
        "scenario_sha256": file_sha256(scenario.path),
        "package_version": scenario.benchmark.version if scenario.benchmark else "unknown",
        "captures": captures,
    }
    manifest_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
