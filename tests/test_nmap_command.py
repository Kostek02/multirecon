"""Tests for D017 scan semantics — nmap argv per action type."""

from envs.action import Action, ActionType
from mrf.executor.nmap import build_nmap_command


def test_legacy_scan_semantics_uses_service_scan_argv():
    action = Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz")
    cmd = build_nmap_command(action, "10.10.1.11-13", scan_semantics="legacy")
    assert "-sV" in cmd
    assert "--open" in cmd
    assert "-sn" not in cmd


def test_distinct_host_discovery_uses_sn():
    action = Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz")
    cmd = build_nmap_command(action, "10.20.1.11-14", scan_semantics="distinct")
    assert cmd == ["nmap", "-oX", "-", "-sn", "10.20.1.11-14"]


def test_distinct_service_scan_uses_sv():
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz")
    cmd = build_nmap_command(action, "10.20.1.11-14", scan_semantics="distinct")
    assert cmd == ["nmap", "-oX", "-", "-sV", "--open", "10.20.1.11-14"]


def test_distinct_subnet_discovery_uses_sn():
    action = Action(type=ActionType.SUBNET_DISCOVERY, target_subnet="user_lan")
    cmd = build_nmap_command(action, "10.20.2.0/24", scan_semantics="distinct")
    assert "-sn" in cmd
    assert "-sV" not in cmd
