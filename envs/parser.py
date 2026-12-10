"""Nmap XML → structured host/service facts (sim-to-real seam with ``mrf.executor``).

Retains hosts from ``-sn`` scans even without open ports so live host-discovery
matches offline fixture semantics.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


def parse_nmap_xml(source: str | Path) -> list[dict[str, Any]]:
    """Parse Nmap XML and return a list of per-host fact dictionaries.

    Each host dict contains:
        host: IP address (preferred) or hostname
        services: list of normalized service names (e.g. ssh, ftp)
        ports: list of dicts with port, service, product, version

    Args:
        source: Path to an XML file or raw XML string.

    Returns:
        List of host fact dictionaries. Hosts with open ports include service
        facts; host-discovery (-sn) scans may return hosts with empty ports.
    """
    xml_text = _read_xml(source)
    root = ET.fromstring(xml_text)
    results: list[dict[str, Any]] = []

    for host_el in root.findall("host"):
        host_id = _host_address(host_el)
        if host_id is None:
            continue

        ports: list[dict[str, Any]] = []
        services: list[str] = []

        for port_el in host_el.findall("ports/port"):
            state_el = port_el.find("state")
            if state_el is None or state_el.get("state") != "open":
                continue

            port_id = port_el.get("portid", "")
            service_el = port_el.find("service")
            service_name = _normalize_service(
                service_el.get("name", "") if service_el is not None else ""
            )
            product = service_el.get("product", "") if service_el is not None else ""
            version = service_el.get("version", "") if service_el is not None else ""

            ports.append(
                {
                    "port": int(port_id) if port_id.isdigit() else port_id,
                    "service": service_name,
                    "product": product,
                    "version": version,
                }
            )
            if service_name and service_name not in services:
                services.append(service_name)

        status_el = host_el.find("status")
        is_up = status_el is not None and status_el.get("state") == "up"
        if ports or is_up:
            results.append({"host": host_id, "services": services, "ports": ports})

    return results


def _read_xml(source: str | Path) -> str:
    if isinstance(source, Path) or (isinstance(source, str) and "\n" not in source and Path(source).exists()):
        return Path(source).read_text(encoding="utf-8")
    return str(source)


def _host_address(host_el: ET.Element) -> str | None:
    for addr in host_el.findall("address"):
        if addr.get("addrtype") == "ipv4":
            return addr.get("addr")
    for addr in host_el.findall("address"):
        if addr.get("addrtype") == "ipv6":
            return addr.get("addr")
    hostname = host_el.find("hostnames/hostname")
    if hostname is not None and hostname.get("name"):
        return hostname.get("name")
    return None


def _normalize_service(name: str) -> str:
    return name.lower().strip() if name else "unknown"
