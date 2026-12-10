"""Sim-to-real scan abstraction — offline fixtures, live nmap, or replay.

``ScanBackend`` is the boundary between the MDP kernel and network execution.
``envs.episode`` consumes ``ScanResult`` (parsed hosts + raw XML for logging).
"""

from __future__ import annotations

import random
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from envs.action import Action, ActionType
from envs.parser import parse_nmap_xml
from envs.state import EnvState
from mrf.config import Scenario
from mrf.scenario.schema import DeceptionProfile, ObservationModel

SCAN_ACTION_TYPES = frozenset(
    {
        ActionType.HOST_DISCOVERY,
        ActionType.SERVICE_SCAN,
        ActionType.SUBNET_DISCOVERY,
    }
)

SCAN_ACTION_TYPE_NAMES: tuple[str, ...] = (
    ActionType.HOST_DISCOVERY.value,
    ActionType.SERVICE_SCAN.value,
    ActionType.SUBNET_DISCOVERY.value,
)


def _merge_deception_hosts(
    parsed_hosts: list[dict[str, Any]],
    scenario: Scenario,
    action: Action,
) -> list[dict[str, Any]]:
    """Inject authored false hosts from deception_profile on service scans."""
    profile: DeceptionProfile = getattr(scenario, "deception_profile", DeceptionProfile())
    if not profile.enabled or action.type is not ActionType.SERVICE_SCAN:
        return parsed_hosts
    if action.target_subnet is None:
        return parsed_hosts
    merged = list(parsed_hosts)
    for fh in profile.false_hosts:
        merged.append(
            {
                "host": fh.ip,
                "services": list(fh.services),
                "ports": [
                    {"port": 22 if s == "ssh" else 80 if s == "http" else 3306, "service": s, "product": "", "version": ""}
                    for s in fh.services
                ],
            }
        )
    return merged


@dataclass(frozen=True)
class ScanResult:
    """Raw and parsed output from one scan invocation."""

    xml_path: Path | None
    parsed_hosts: list[dict[str, Any]]
    raw_xml: str | None = None
    fixture_id: str | None = None
    backend_mode: str = "offline_fixture"
    scan_execution: str | None = None
    scan_duration_ms: int | None = None
    stochastic_applied: bool = False
    scan_failed: bool = False
    false_positives_injected: int = 0
    detections_suppressed: int = 0


class ScanBackend(ABC):
    """Execute scan actions; return None for pivot/stop.

    Implementations: ``OfflineFixtureBackend``, ``LiveNmapBackend``, ``ReplayScanBackend``.
    """

    @abstractmethod
    def scan(self, action: Action, scenario: Scenario, state: EnvState) -> ScanResult | None:
        """Execute a scan action. Returns None for non-scan actions."""


class OfflineFixtureBackend(ScanBackend):
    """Load pre-recorded Nmap XML fixtures from scenario package directories."""

    def scan(self, action: Action, scenario: Scenario, state: EnvState) -> ScanResult | None:
        if action.type not in SCAN_ACTION_TYPES:
            return None
        if action.target_subnet is None:
            return ScanResult(xml_path=None, parsed_hosts=[], raw_xml=None, backend_mode="offline_fixture")

        xml_path = scenario.fixture_path(action.type.value, action.target_subnet)
        if xml_path is None or not xml_path.is_file():
            return ScanResult(xml_path=None, parsed_hosts=[], raw_xml=None, backend_mode="offline_fixture")

        raw_xml = xml_path.read_text(encoding="utf-8")
        parsed_hosts = parse_nmap_xml(xml_path)
        parsed_hosts = _merge_deception_hosts(parsed_hosts, scenario, action)
        return ScanResult(
            xml_path=xml_path,
            parsed_hosts=parsed_hosts,
            raw_xml=raw_xml,
            fixture_id=xml_path.name,
            backend_mode="offline_fixture",
        )


def _apply_stochastic_observation(
    parsed_hosts: list[dict[str, Any]],
    *,
    model: ObservationModel,
    rng: random.Random,
    scenario: Scenario,
    subnet: str,
) -> tuple[list[dict[str, Any]], int, int]:
    """Apply detection probability, scan failure, and false positives to parsed hosts."""
    if not model.enabled:
        return parsed_hosts, 0, 0

    if model.scan_failure_p > 0.0 and rng.random() < model.scan_failure_p:
        return [], 0, 0

    suppressed = 0
    filtered: list[dict[str, Any]] = []
    for host in parsed_hosts:
        if model.detection_p < 1.0 and rng.random() > model.detection_p:
            suppressed += 1
            continue
        filtered.append(host)

    false_positives = 0
    if model.false_positive_rate > 0.0 and rng.random() < model.false_positive_rate:
        fp_ip = f"10.99.{rng.randint(1, 254)}.{rng.randint(1, 254)}"
        filtered.append(
            {
                "host": fp_ip,
                "services": ["http"],
                "ports": [
                    {
                        "port": 80,
                        "service": "http",
                        "product": "",
                        "version": "",
                    }
                ],
            }
        )
        false_positives = 1

    return filtered, false_positives, suppressed


class StochasticFixtureBackend(ScanBackend):
    """Offline fixtures with seedable stochastic observation noise (v2 research phase)."""

    def __init__(self, *, seed: int | None = None) -> None:
        self._seed = seed
        self._rng = random.Random(seed)
        self._inner = OfflineFixtureBackend()

    def scan(self, action: Action, scenario: Scenario, state: EnvState) -> ScanResult | None:
        base = self._inner.scan(action, scenario, state)
        if base is None:
            return None

        model = getattr(scenario, "observation_model", None) or ObservationModel()
        if not model.enabled:
            return base

        subnet = action.target_subnet or ""
        filtered, fp_count, suppressed = _apply_stochastic_observation(
            list(base.parsed_hosts),
            model=model,
            rng=self._rng,
            scenario=scenario,
            subnet=subnet,
        )
        return ScanResult(
            xml_path=base.xml_path,
            parsed_hosts=filtered,
            raw_xml=base.raw_xml,
            fixture_id=base.fixture_id,
            backend_mode="stochastic_fixture",
            scan_execution=base.scan_execution,
            scan_duration_ms=base.scan_duration_ms,
            stochastic_applied=True,
            scan_failed=len(filtered) == 0 and len(base.parsed_hosts) > 0 and suppressed > 0,
            false_positives_injected=fp_count,
            detections_suppressed=suppressed,
        )
