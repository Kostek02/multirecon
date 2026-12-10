"""Heuristic rule catalogue with short literature pointers."""

from __future__ import annotations

HEURISTIC_RULES: dict[str, dict[str, str]] = {
    "R1": {
        "summary": "Stop when service catalogue fully discovered",
        "literature_ref": "PTES §2 Intelligence Gathering — sufficiency when enumeration complete; NIST SP 800-115 §5.1",
    },
    "R2": {
        "summary": "Pivot discovered hosts that unlock new reachable subnets",
        "literature_ref": "MITRE ATT&CK TA0008 Lateral Movement planning; PTES pivot workflow",
    },
    "R3": {
        "summary": "Service-scan subnets with discovered hosts lacking port/service detail",
        "literature_ref": "PTES Vulnerability Analysis / MITRE TA0007 Discovery",
    },
    "R4": {
        "summary": "Host-discovery on reachable subnets with no discovered hosts yet",
        "literature_ref": "MITRE TA0043 Active Scan; NIST SP 800-115 host discovery",
    },
    "R5": {
        "summary": "Service-scan when hosts known but services still missing on a subnet",
        "literature_ref": "PTES service enumeration; CWE-200 information exposure mapping",
    },
    "R6": {
        "summary": "Under budget pressure, prefer host_discovery over service_scan",
        "literature_ref": "Opportunity-cost recon heuristic; budget-aware scan ordering (methodology D005)",
    },
    "R7": {
        "summary": "Stop when no productive action remains",
        "literature_ref": "Termination when action space exhausted; recon-only scope boundary",
    },
}

HEURISTIC_RULES_DOC = "\n".join(
    f"  {rule_id}  {spec['summary']} ({spec['literature_ref']})"
    for rule_id, spec in HEURISTIC_RULES.items()
)
