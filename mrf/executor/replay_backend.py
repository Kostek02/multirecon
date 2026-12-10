"""Deterministic replay of recorded scans — audit/debug only, not in experiment YAML enum."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from envs.action import Action, ActionType
from envs.parser import parse_nmap_xml
from envs.state import EnvState
from mrf.config import Scenario
from mrf.executor.scan_backend import SCAN_ACTION_TYPES, ScanBackend, ScanResult


class ReplayScanBackend(ScanBackend):
    """Re-execute ``replay.json`` steps using stored ``scans/*.xml`` from a prior episode."""

    def __init__(self, episode_dir: Path, replay_steps: list[dict[str, Any]]) -> None:
        self.episode_dir = Path(episode_dir)
        self._scan_by_step: dict[int, str | None] = {}
        for entry in replay_steps:
            step = int(entry["step"])
            scan_xml = entry.get("scan_xml")
            self._scan_by_step[step] = scan_xml

        self._current_step = 1

    def begin_step(self, step: int) -> None:
        self._current_step = step

    def scan(self, action: Action, scenario: Scenario, state: EnvState) -> ScanResult | None:
        if action.type not in SCAN_ACTION_TYPES:
            return None

        scan_xml = self._scan_by_step.get(self._current_step)
        if not scan_xml:
            return ScanResult(
                xml_path=None,
                parsed_hosts=[],
                raw_xml=None,
                backend_mode="replay",
            )

        xml_path = self.episode_dir / scan_xml
        if not xml_path.is_file():
            return ScanResult(
                xml_path=None,
                parsed_hosts=[],
                raw_xml=None,
                backend_mode="replay",
            )

        raw_xml = xml_path.read_text(encoding="utf-8")
        parsed_hosts = parse_nmap_xml(xml_path)
        return ScanResult(
            xml_path=xml_path,
            parsed_hosts=parsed_hosts,
            raw_xml=raw_xml,
            fixture_id=xml_path.name,
            backend_mode="replay",
        )
