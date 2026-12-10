"""Tests for Nmap XML parser (FP-0)."""

from pathlib import Path

import pytest

from envs.parser import parse_nmap_xml

FIXTURE = Path(__file__).resolve().parents[1] / "prototype" / "fixtures" / "sample_nmap.xml"


def test_parse_fixture_returns_two_hosts():
    hosts = parse_nmap_xml(FIXTURE)
    assert len(hosts) == 2


def test_parse_ssh_host():
    hosts = parse_nmap_xml(FIXTURE)
    ssh_host = next(h for h in hosts if h["host"] == "10.10.10.10")
    assert "ssh" in ssh_host["services"]
    assert ssh_host["ports"][0]["port"] == 22
    assert ssh_host["ports"][0]["product"] == "OpenSSH"


def test_parse_ftp_host():
    hosts = parse_nmap_xml(FIXTURE)
    ftp_host = next(h for h in hosts if h["host"] == "10.10.10.11")
    assert "ftp" in ftp_host["services"]
    assert ftp_host["ports"][0]["port"] == 21


def test_parse_xml_string():
    xml = FIXTURE.read_text(encoding="utf-8")
    hosts = parse_nmap_xml(xml)
    assert len(hosts) == 2


def test_host_discovery_includes_up_hosts_without_ports():
    xml = """<?xml version="1.0"?>
    <nmaprun>
      <host>
        <status state="up" reason="arp-response"/>
        <address addr="10.10.1.11" addrtype="ipv4"/>
      </host>
      <host>
        <status state="up" reason="arp-response"/>
        <address addr="10.10.1.12" addrtype="ipv4"/>
      </host>
    </nmaprun>"""
    hosts = parse_nmap_xml(xml)
    assert len(hosts) == 2
    assert hosts[0]["ports"] == []
    assert hosts[0]["services"] == []


def test_closed_ports_excluded():
    xml = """<?xml version="1.0"?>
    <nmaprun>
      <host>
        <address addr="10.0.0.1" addrtype="ipv4"/>
        <ports>
          <port protocol="tcp" portid="22">
            <state state="closed"/>
            <service name="ssh"/>
          </port>
        </ports>
      </host>
    </nmaprun>"""
    assert parse_nmap_xml(xml) == []

KALI_FIXTURE = Path(__file__).resolve().parents[1] / "prototype" / "fixtures" / "kali_ssh_scan.xml"


@pytest.mark.skipif(not KALI_FIXTURE.exists(), reason="real scan fixture not captured yet")
def test_parse_real_ssh_scan_fixture():
    hosts = parse_nmap_xml(KALI_FIXTURE)
    assert len(hosts) == 1
    host = hosts[0]
    assert host["host"] == "10.10.10.10"
    assert "ssh" in host["services"]
    assert host["ports"][0]["port"] == 22
    assert "OpenSSH" in host["ports"][0]["product"]
