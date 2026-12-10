"""Live Nmap execution with docker sidecar fallback (macOS sim-to-real).

When the host cannot route to scenario subnets, scans run inside ``instrumentisto/nmap``
on the scenario Docker network — same path as ``mrf-benchmark capture-fixtures``.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from envs.action import Action, ActionType
from envs.parser import parse_nmap_xml
from envs.state import EnvState
from mrf.config import Scenario
from mrf.executor.scan_backend import SCAN_ACTION_TYPES, ScanBackend, ScanResult

DOCKER_NMAP_IMAGE = "instrumentisto/nmap"
LOCAL_SUBPROCESS_TIMEOUT_S = 8


def _scan_target(scenario: Scenario, subnet: str) -> str | None:
    ranges = scenario.ground_truth.get("scan_ranges", {})
    target = ranges.get(subnet)
    if target:
        return str(target)
    for spec in scenario.subnets:
        if spec.id == subnet:
            return spec.cidr
    return None


def _live_scan_targets(scenario: Scenario, subnet: str, action: Action) -> list[str]:
    """Resolve nmap target list for a subnet scan action."""
    target = _scan_target(scenario, subnet)
    if target is None:
        return []
    if "," in target:
        return [part.strip() for part in target.split(",") if part.strip()]
    if "/" not in target:
        return [target]
    if scenario.scan_semantics == "distinct" and action.type in (
        ActionType.HOST_DISCOVERY,
        ActionType.SUBNET_DISCOVERY,
    ):
        return [target]
    host_ips = [host.ip for host in scenario.hosts if host.subnet == subnet]
    if host_ips:
        return host_ips
    return [target]


def build_nmap_command(
    action: Action,
    targets: str | list[str],
    *,
    scan_semantics: str = "legacy",
) -> list[str]:
    """Map a reconnaissance action to an nmap argv list (D017)."""
    target_list = [targets] if isinstance(targets, str) else list(targets)
    base = ["nmap", "-oX", "-"]
    if action.type not in (
        ActionType.HOST_DISCOVERY,
        ActionType.SERVICE_SCAN,
        ActionType.SUBNET_DISCOVERY,
    ):
        raise ValueError(f"unsupported scan action: {action.type}")
    if scan_semantics == "legacy":
        return base + ["-sV", "--open", *target_list]
    if action.type is ActionType.SERVICE_SCAN:
        return base + ["-sV", "--open", *target_list]
    return base + ["-sn", *target_list]


def _subnet_docker_network(scenario: Scenario, subnet_id: str) -> str | None:
    for spec in scenario.subnets:
        if spec.id == subnet_id:
            return spec.docker_network
    return None


class LiveNmapBackend(ScanBackend):
    """Real nmap subprocess or docker sidecar; records ``scan_execution`` in logs."""

    def __init__(self, *, nmap_bin: str | None = None, timeout_s: int = 120) -> None:
        self.nmap_bin = nmap_bin or shutil.which("nmap") or "nmap"
        self.timeout_s = timeout_s

    @classmethod
    def default(cls) -> LiveNmapBackend:
        return cls()

    def _run_subprocess(self, cmd: list[str], *, timeout_s: int | None = None) -> str:
        limit = self.timeout_s if timeout_s is None else timeout_s
        try:
            completed = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=False,
                timeout=limit,
            )
        except (OSError, subprocess.TimeoutExpired):
            return ""
        return completed.stdout or ""

    def _run_docker_sidecar(self, cmd: list[str], docker_network: str) -> str:
        if shutil.which("docker") is None:
            return ""
        docker_cmd = [
            "docker",
            "run",
            "--rm",
            "--pull=missing",
            "--network",
            docker_network,
            DOCKER_NMAP_IMAGE,
            *cmd[1:],
        ]
        try:
            completed = subprocess.run(
                docker_cmd,
                capture_output=True,
                text=True,
                check=False,
                timeout=self.timeout_s,
            )
        except (OSError, subprocess.TimeoutExpired):
            return ""
        return completed.stdout or ""

    def _result_from_xml(self, raw_xml: str, *, scan_execution: str | None) -> ScanResult:
        if not raw_xml.strip():
            return ScanResult(
                xml_path=None,
                parsed_hosts=[],
                raw_xml=None,
                backend_mode="live",
                scan_execution=scan_execution,
            )

        with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False, encoding="utf-8") as tmp:
            tmp.write(raw_xml)
            xml_path = Path(tmp.name)

        try:
            parsed_hosts: list[dict[str, Any]] = parse_nmap_xml(xml_path)
        except Exception:
            parsed_hosts = []
        return ScanResult(
            xml_path=xml_path,
            parsed_hosts=parsed_hosts,
            raw_xml=raw_xml,
            backend_mode="live",
            scan_execution=scan_execution,
        )

    def scan(self, action: Action, scenario: Scenario, state: EnvState) -> ScanResult | None:
        if action.type not in SCAN_ACTION_TYPES:
            return None
        if action.target_subnet is None:
            return ScanResult(xml_path=None, parsed_hosts=[], raw_xml=None, backend_mode="live")

        targets = _live_scan_targets(scenario, action.target_subnet, action)
        if not targets:
            return ScanResult(xml_path=None, parsed_hosts=[], raw_xml=None, backend_mode="live")

        cmd = build_nmap_command(action, targets, scan_semantics=scenario.scan_semantics)
        cmd[0] = self.nmap_bin

        raw_xml = self._run_subprocess(cmd, timeout_s=LOCAL_SUBPROCESS_TIMEOUT_S)
        result = self._result_from_xml(raw_xml, scan_execution="subprocess")
        if result.parsed_hosts:
            return result

        docker_network = _subnet_docker_network(scenario, action.target_subnet)
        if docker_network:
            sidecar_xml = self._run_docker_sidecar(cmd, docker_network)
            sidecar_result = self._result_from_xml(sidecar_xml, scan_execution="docker_sidecar")
            if sidecar_result.parsed_hosts:
                return sidecar_result
            return sidecar_result

        return result


def create_scan_backend(backend_mode: str, *, seed: int | None = None) -> ScanBackend:
    """Factory for scan backends by mode name."""
    if backend_mode == "live":
        return LiveNmapBackend.default()
    from mrf.executor.scan_backend import OfflineFixtureBackend, StochasticFixtureBackend

    if backend_mode == "stochastic_fixture":
        return StochasticFixtureBackend(seed=seed)
    return OfflineFixtureBackend()


def capture_subnet_scan_xml(
    scenario: Scenario,
    subnet: str,
    output_path: Path,
    *,
    action_type: str = "service_scan",
) -> int:
    """Run nmap for a subnet range and write XML to output_path. Returns parsed host count."""
    backend = LiveNmapBackend.default()
    action = Action(type=ActionType(action_type), target_subnet=subnet)
    targets = _live_scan_targets(scenario, subnet, action)
    if not targets:
        raise ValueError(f"no scan range for subnet {subnet}")

    cmd = build_nmap_command(action, targets, scan_semantics=scenario.scan_semantics)
    cmd[0] = backend.nmap_bin

    raw_xml = backend._run_subprocess(cmd, timeout_s=LOCAL_SUBPROCESS_TIMEOUT_S)
    hosts = parse_nmap_xml_from_string(raw_xml) if raw_xml.strip() else []

    if not hosts:
        docker_network = _subnet_docker_network(scenario, subnet)
        if docker_network:
            raw_xml = backend._run_docker_sidecar(cmd, docker_network)
            hosts = parse_nmap_xml_from_string(raw_xml) if raw_xml.strip() else []

    if not raw_xml.strip():
        raise RuntimeError(f"nmap capture for {subnet} produced no output")

    output_path.write_text(raw_xml, encoding="utf-8")
    if not hosts:
        hosts = parse_nmap_xml(output_path)
    if not hosts:
        raise RuntimeError(f"nmap capture for {subnet} produced no hosts")
    return len(hosts)


def parse_nmap_xml_from_string(xml_text: str) -> list[dict[str, Any]]:
    """Parse Nmap XML from a string (temp file wrapper around parse_nmap_xml)."""
    if not xml_text.strip():
        return []
    with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False, encoding="utf-8") as tmp:
        tmp.write(xml_text)
        path = Path(tmp.name)
    try:
        return parse_nmap_xml(path)
    finally:
        path.unlink(missing_ok=True)
