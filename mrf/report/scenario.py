"""Generate scenario reports from YAML definitions."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from envs.action import all_action_types, valid_actions
from envs.observation import observation_size
from envs.state import EnvState
from mrf.benchmark.validate import ACTION_PTES_PHASES, validate_benchmark
from mrf.config import Scenario, load_scenario, load_scenario_by_id
from mrf.logging.provenance import file_sha256
from mrf.report.topology_diagram import (
    logical_topology_mermaid as _mermaid_topology,
    pivot_graph_mermaid as _pivot_graph_mermaid,
)

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _subnet_table(scenario: Scenario) -> str:
    lines = ["| Subnet | CIDR | Initially reachable | Internal |", "| --- | --- | --- | --- |"]
    for subnet in scenario.subnets:
        lines.append(
            f"| {subnet.id} | {subnet.cidr} | {subnet.initially_reachable} | {subnet.internal} |"
        )
    return "\n".join(lines)


def _host_table(scenario: Scenario) -> str:
    lines = [
        "| Host | IP | Subnet | Role | Critical | Services | Misconfigurations | Pivot targets |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for host in scenario.hosts:
        services = ", ".join(f"{s.name}:{s.port}" for s in host.services)
        misconfigs = ", ".join(host.misconfigurations) or "—"
        pivots = ", ".join(host.pivot_targets) or "—"
        lines.append(
            f"| {host.id} | {host.ip} | {host.subnet} | {host.role} | {host.critical} | "
            f"{services} | {misconfigs} | {pivots} |"
        )
    return "\n".join(lines)


def _physical_deployment_mermaid(scenario: Scenario) -> str:
    dmz = next((s for s in scenario.subnets if s.initially_reachable), scenario.subnets[0])
    internal_subnets = [s for s in scenario.subnets if not s.initially_reachable]
    docker_lines = [f'        DMZ["{dmz.docker_network}\\n{dmz.cidr}"]']
    pivot_edges = ""
    if internal_subnets:
        first_internal = internal_subnets[0]
        docker_lines.append(f'        INT["{first_internal.docker_network}\\n{first_internal.cidr}"]')
        pivot_edges = (
            f"    Nmap -->|\"TCP scans\"| DMZ\n"
            f"    Nmap -.->|\"after pivot action\"| INT"
        )
    else:
        pivot_edges = '    Nmap -->|"TCP scans"| DMZ'
    docker_block = "\n".join(docker_lines)
    return f"""```mermaid
flowchart LR
    subgraph host [macOS Host]
        subgraph kali [Kali VM VirtualBox]
            Nmap[real Nmap]
        end
        subgraph docker [Docker Desktop]
{docker_block}
        end
    end
    {pivot_edges}
```"""


def _docker_container_table(scenario: Scenario) -> str:
    lines = [
        "| Host | Container | Primary IP | Docker network | Real service |",
        "| --- | --- | --- | --- | --- |",
    ]
    network_by_subnet = {s.id: s.docker_network for s in scenario.subnets}
    service_labels = {
        "ssh": "OpenSSH",
        "http": "HTTP",
        "mysql": "MySQL",
    }
    for host in scenario.hosts:
        services = host.services
        real = ", ".join(
            f"{service_labels.get(s.name, s.name)}:{s.port}" for s in services
        ) or "—"
        lines.append(
            f"| {host.id} | `{host.container}` | {host.ip} | "
            f"`{network_by_subnet.get(host.subnet, host.subnet)}` | {real} |"
        )
        if host.role == "pivot" and host.pivot_targets:
            internal_net = next(
                (network_by_subnet[t] for t in host.pivot_targets if t in network_by_subnet),
                None,
            )
            if internal_net:
                lines.append(
                    f"| {host.id} (secondary NIC) | `{host.container}` | dual-homed | "
                    f"`{internal_net}` | pivot bridge |"
                )
    return "\n".join(lines)


def _benchmark_overview_rows(scenario: Scenario) -> str:
    rows = [
        f"| Difficulty | {scenario.difficulty} |",
        f"| Hosts | {len(scenario.hosts)} |",
        f"| Subnets | {len(scenario.subnets)} |",
    ]
    if scenario.benchmark:
        b = scenario.benchmark
        rows.extend(
            [
                f"| Benchmark version | {b.version} |",
                f"| Tier | {b.tier} |",
                f"| Validation status | {b.validation_status} |",
                f"| Tags | {', '.join(b.tags) or '—'} |",
            ]
        )
        if b.expected_episode_length:
            ep = b.expected_episode_length
            rows.append(f"| Expected episode (optimal) | {ep.optimal_actions} actions |")
        rows.append(f"| Confirmatory scope | {b.confirmatory_scope} |")
    return "\n".join(rows)


def _benchmark_metadata_section(scenario: Scenario) -> str:
    if scenario.benchmark is None:
        return ""
    b = scenario.benchmark
    objectives = "\n".join(f"- {o}" for o in b.learning_objectives)
    return f"""## Benchmark metadata

- **Real-world analogue:** {b.real_world_analogue}
- **Package root:** `{scenario.package_root.relative_to(_REPO_ROOT)}`

### Learning objectives

{objectives}

"""


def _scientific_model_section() -> str:
    return """## Scientific model (v1.0 charter)

| Abstraction | Models | Sufficient for v1.0? |
| --- | --- | --- |
| Actions | host_discovery, service_scan, subnet_discovery, pivot, stop | Yes — PTES discovery → enumeration → lateral decision → terminate |
| Scans | Real Nmap (live) or captured XML (offline) | Yes — observation channel only |
| Knowledge | Parser-derived host/port/service facts | Yes — strategies never see ground truth |
| Observation | Coarse int vector (catalogue flags + counts) | Yes for tabular RL; aliasing documented |
| Reward | Information − cost − redundancy + pivot bonus | Training signal only — independent of evaluation DVs |
| Pivot | Metadata unlock after discovery (D006) | Yes — recon-only scope |
| Stopping | Strategy selects STOP; no VoI model | Yes — stopping quality measured post-hoc |
| Coverage | Ratios vs hidden ground truth (eval only) | Yes — tier-scoped claims |

"""


def _threat_boundary_section() -> str:
    return """## Threat boundary

**MultiRecon models faithfully:**
- Reconnaissance decision-making under partial observability
- Network/host/service discovery via scan actions
- Opportunity cost (budget, distractors)
- Information coverage and stopping trade-offs
- Sim-to-real at the **scan-parse-knowledge** boundary

**MultiRecon intentionally abstracts (recon-only research scope):**
- Credential attacks, exploitation chains, privesc, persistence, post-exploitation
- Real lateral movement mechanics (tunnels, SOCKS, token abuse)
- Defender behaviour, noise on the wire, IDS evasion
- Business context beyond scenario narrative

Downstream utility is a deterministic knowledge predicate — not exploitation.

"""


def _threat_model_section(scenario: Scenario) -> str:
    initial = ", ".join(f"`{s}`" for s in scenario.initial_reachable_subnets)
    return f"""## Threat model

- **Attacker position:** External (Kali VM); no initial internal access.
- **Initial visibility:** Subnets {initial} only.
- **Trust assumptions:** Abstract pivot succeeds when pivot host is discovered and misconfiguration metadata matches (D003, D006).
- **Objective:** Discover critical assets ({", ".join(f"`{a}`" for a in scenario.critical_assets)}) via reconnaissance before stopping.
- **Out of scope:** Real exploitation, credential brute force, tunnel configuration.

"""


def _expected_progression_section(scenario: Scenario) -> str:
    result = validate_benchmark(scenario)
    lines = ["## Expected reconnaissance progression (oracle reference)", ""]
    for i, step in enumerate(result.oracle_path, 1):
        target = step.target_subnet or step.target_host or "—"
        lines.append(f"{i}. `{step.action}` → {target}")
    lines.append("")
    lines.append(f"Expected action cost: **{result.expected_action_cost}** (excluding redundancy).")
    lines.append(f"Action budget: **{scenario.action_budget}** "
                 f"({round(result.expected_action_cost / scenario.action_budget * 100, 1)}% at oracle).")
    if result.warnings:
        lines.append("")
        lines.append("Validator notes:")
        for warning in result.warnings:
            lines.append(f"- `{warning.code}`: {warning.message}")
    lines.append("")
    return "\n".join(lines)


def _observation_breakdown(scenario: Scenario) -> str:
    catalogue = ", ".join(scenario.service_catalogue)
    return f"""## Observation dimensions

| Component | Count |
| --- | ---: |
| Service flags ({catalogue}) | {len(scenario.service_catalogue)} |
| Host count | 1 |
| Service count | 1 |
| Reachable subnet count | 1 |
| **Total** | {observation_size(scenario)} |

"""


def _limitations_section(scenario: Scenario) -> str:
    result = validate_benchmark(scenario)
    lines = ["## Limitations", ""]
    if scenario.benchmark:
        tier = scenario.benchmark.tier
        if tier == "validation":
            lines.append(
                "- **Validation tier (D015):** Suitable for pipeline validation and recon-vs-no-recon; "
                "not designed to discriminate heuristic, human, and RL strategies."
            )
        if scenario.benchmark.validation_status == "validated_offline":
            lines.append(
                "- **validated_offline:** Static validation only; fixtures may be synthetic. "
                "Not used for MSc hypothesis claims until live capture and experiment matrix exist."
            )
    for warning in result.warnings:
        lines.append(f"- **{warning.code}:** {warning.message}")
    lines.append(
        "- **Single optimal path:** No competing routes to critical assets in shipped YAML "
        "(see [benchmark_validity.md](../../benchmark_validity.md))."
    )
    lines.append(
        "- Exploitation and pivot side-effects remain **abstract**; only scan I/O is real."
    )
    lines.append("")
    validation_rel = f"docs/generated/scenarios/{scenario.id}_validation.md"
    lines.append(
        f"Run `mrf-benchmark validate {scenario.id}` for the full validation report "
        f"([`{validation_rel}`](../../generated/scenarios/{scenario.id}_validation.md))."
    )
    lines.append("")
    return "\n".join(lines)


def _fixture_provenance_section(scenario: Scenario) -> str:
    if scenario.fixtures_dir is None:
        return ""
    manifest = scenario.fixtures_dir / "manifest.json"
    if not manifest.is_file():
        return ""
    return f"- Offline fixtures: `{scenario.fixtures_dir.relative_to(_REPO_ROOT)}` (see `manifest.json`)\n"


def _connectivity_matrix(scenario: Scenario) -> str:
    """Framework reconnaissance reachability (not full L3 routing table)."""
    pivot_hosts = scenario.ground_truth.get("pivot_hosts", {})
    pivot_subnet_unlocks: dict[str, list[str]] = {}
    for host_id, targets in pivot_hosts.items():
        pivot_subnet_unlocks[host_id] = list(targets)

    pivot_label = ", ".join(f"`pivot({h})`" for h in pivot_hosts) or "pivot"
    internal_subnets = [s.id for s in scenario.subnets if not s.initially_reachable]

    lines = [
        "### Reconnaissance reachability (framework)",
        "",
        "| Source | Target | Initially | After pivot | Mechanism |",
        "| --- | --- | --- | --- | --- |",
    ]
    for subnet in scenario.subnets:
        initial = subnet.id in scenario.initial_reachable_subnets
        after = initial or subnet.id in {
            t for targets in pivot_subnet_unlocks.values() for t in targets
        }
        lines.append(
            f"| Kali / strategies | `{subnet.id}` subnet scans | "
            f"{'Yes' if initial else 'No'} | {'Yes' if after else 'No'} | "
            f"Real Nmap or offline fixture |"
        )

    lines.extend(
        [
            "",
            "### Host discovery (via subnet scans)",
            "",
            "| Host | Subnet | Initially reachable subnet | Requires pivot first |",
            "| --- | --- | --- | --- |",
        ]
    )
    for host in scenario.hosts:
        in_initial = host.subnet in scenario.initial_reachable_subnets
        lines.append(
            f"| {host.id} | {host.subnet} | {'Yes' if in_initial else 'No'} | "
            f"{'Yes' if not in_initial else 'No'} |"
        )

    lines.append("")
    lines.append("### Pivot rules")
    lines.append("")
    for host_id, targets in sorted(pivot_subnet_unlocks.items()):
        lines.append(f"- `{host_id}` unlocks: {', '.join(f'`{t}`' for t in targets)}")
    if internal_subnets:
        lines.append("")
        lines.append(f"Internal subnets ({', '.join(f'`{s}`' for s in internal_subnets)}) require {pivot_label}.")
    return "\n".join(lines)


def _observation_breakdown(scenario: Scenario) -> str:
    catalogue = ", ".join(scenario.service_catalogue)
    return f"""## Observation dimensions

| Component | Count |
| --- | ---: |
| Service flags ({catalogue}) | {len(scenario.service_catalogue)} |
| Host count | 1 |
| Service count | 1 |
| Reachable subnet count | 1 |
| **Total** | {observation_size(scenario)} |

"""


def _action_catalogue(scenario: Scenario) -> str:
    lines = ["| Action | Cost |", "| --- | ---: |"]
    for action_type in all_action_types():
        lines.append(f"| {action_type.value} | {scenario.action_costs[action_type.value]} |")
    return "\n".join(lines)


def _initial_branching_factor(scenario: Scenario) -> int:
    state = EnvState.initial(scenario)
    return len(valid_actions(state, scenario))


def _action_phase_table() -> str:
    lines = ["| Action | PTES / MITRE phase |", "| --- | --- |"]
    for action, phase in ACTION_PTES_PHASES.items():
        lines.append(f"| `{action}` | {phase} |")
    return "\n".join(lines)


def generate_scenario_report(
    scenario: Scenario,
    *,
    checkpoint_path: Path | str | None = None,
) -> str:
    """Build a markdown scenario report from a loaded scenario."""
    scan_ranges = scenario.ground_truth.get("scan_ranges", {})
    critical = ", ".join(scenario.critical_assets)
    obs_dim = observation_size(scenario)

    gt_filter_note = ""
    if scenario.ground_truth_filter:
        gt_filter_note = (
            "\n- **ground_truth_filter:** Phantom IPs outside the scenario host list are "
            "dropped before knowledge merge (D018)."
        )

    checkpoint_note = ""
    if checkpoint_path is not None:
        path = Path(checkpoint_path)
        if path.is_file():
            checkpoint_note = (
                f"\n## Q-Learning checkpoint reference\n\n"
                f"- Path: `{path}`\n"
                f"- SHA256: `{file_sha256(path)}`\n"
            )

    return f"""# {scenario.name} (`{scenario.id}`)

> Auto-generated from `{scenario.path.relative_to(_REPO_ROOT)}` — do not edit by hand.

## Overview

| Property | Value |
| --- | --- |
| Critical assets | {critical} |
| Action budget | {scenario.action_budget} |
| Observation dimensions | {obs_dim} |
| Initial branching factor | {_initial_branching_factor(scenario)} |
| Scenario SHA256 | `{file_sha256(scenario.path)}` |
{_benchmark_overview_rows(scenario)}

{_benchmark_metadata_section(scenario)}{_scientific_model_section()}{_threat_boundary_section()}{_threat_model_section(scenario)}## Deployment

- Compose: `{scenario.compose_file.relative_to(_REPO_ROOT)}`
- Build context: `{scenario.build_context_root.relative_to(_REPO_ROOT)}`
- Package: `{scenario.package_root.relative_to(_REPO_ROOT)}`
- Initial reachable subnets: {", ".join(scenario.initial_reachable_subnets)}
- Reset: `mrf-reset {scenario.id}`
- Validate: `mrf-benchmark validate {scenario.id}`
{_fixture_provenance_section(scenario)}
## Physical deployment (real integration)

{_physical_deployment_mermaid(scenario)}

## Logical topology

{_mermaid_topology(scenario)}

## Pivot graph

{_pivot_graph_mermaid(scenario)}

## Docker containers (real targets)

{_docker_container_table(scenario)}

## Connectivity matrix

{_connectivity_matrix(scenario)}

## Subnets

{_subnet_table(scenario)}

## Host inventory

{_host_table(scenario)}

## Action catalogue

{_action_catalogue(scenario)}

## Action–phase mapping

{_action_phase_table()}

{_observation_breakdown(scenario)}{_expected_progression_section(scenario)}## Scan ranges (evaluation)

| Subnet | Range |
| --- | --- |
""" + "\n".join(f"| {subnet} | `{rng}` |" for subnet, rng in sorted(scan_ranges.items())) + f"""

## Sim-to-real mapping

| Mode | Reconnaissance | Targets |
| --- | --- | --- |
| Offline (`backend_mode: offline_fixture`) | Pre-recorded Nmap XML from package `fixtures/` | Same IPs and services |
| Live (`backend_mode: live`) | Subprocess `nmap -oX` via `LiveNmapBackend` | Docker containers on bridge networks |
| Replay | Replays logged XML from prior episodes | Determinism audits |

Kali VM → Docker routing validated June 2026 ([implementation_details.md](../../implementation_details.md)).{gt_filter_note}

## Research assumptions

- Partial observability at episode start (only initially reachable subnets).
- Exploitation is abstract; reconnaissance uses real or fixture-derived Nmap output.
- Ground truth is used for metrics only and is never exposed to strategies.

{_limitations_section(scenario)}{checkpoint_note}
"""


def write_scenario_report(
    scenario_id: str,
    output_path: Path | str | None = None,
    *,
    checkpoint_path: Path | str | None = None,
) -> Path:
    """Generate and write a scenario markdown report."""
    scenario = load_scenario_by_id(scenario_id)
    if output_path is None:
        out = _REPO_ROOT / "docs" / "generated" / "scenarios" / f"{scenario_id}.md"
    else:
        out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        generate_scenario_report(scenario, checkpoint_path=checkpoint_path),
        encoding="utf-8",
    )
    from mrf.benchmark.validate import validate_benchmark, write_validation_report

    validation = validate_benchmark(scenario)
    validation_out = out.parent / f"{scenario_id}_validation.md"
    write_validation_report(validation, validation_out)
    return out


def write_scenario_report_from_path(
    scenario_path: Path | str,
    output_path: Path | str,
    *,
    checkpoint_path: Path | str | None = None,
) -> Path:
    scenario = load_scenario(scenario_path)
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        generate_scenario_report(scenario, checkpoint_path=checkpoint_path),
        encoding="utf-8",
    )
    return out
