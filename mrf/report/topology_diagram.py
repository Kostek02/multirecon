"""Mermaid topology diagrams for benchmark scenarios."""

from __future__ import annotations

from pathlib import Path

from mrf.benchmark.oracle_derive import OracleStep, derive_oracle_path
from mrf.config import Scenario, load_scenario_by_id

_REPO_ROOT = Path(__file__).resolve().parents[2]

_ROLE_SUFFIX = {
    "critical": " ★",
    "pivot": " ⇄",
    "distractor": " (dist)",
    "standard": "",
}


def _nid(name: str) -> str:
    return name.replace("-", "_")


def logical_topology_mermaid(scenario: Scenario) -> str:
    """Subnet-grouped host topology with pivot unlock edges."""
    lines = ["```mermaid", "flowchart TB", "    attacker[Attacker]"]

    hosts_by_subnet: dict[str, list] = {}
    for host in scenario.hosts:
        hosts_by_subnet.setdefault(host.subnet, []).append(host)

    for subnet in scenario.subnets:
        sid = _nid(subnet.id)
        lines.append(f'    subgraph {sid} ["{subnet.id} — {subnet.cidr}"]')
        for host in sorted(hosts_by_subnet.get(subnet.id, []), key=lambda h: h.id):
            suffix = _ROLE_SUFFIX.get(host.role, "")
            if host.critical:
                suffix = " ★"
            lines.append(f'        {_nid(host.id)}["{host.id}{suffix}\\n{host.ip}"]')
        lines.append("    end")
        if subnet.initially_reachable:
            lines.append(f"    attacker --> {sid}")

    for host in scenario.hosts:
        if host.pivot_targets:
            src = _nid(host.id)
            for target in host.pivot_targets:
                lines.append(f"    {src} -. pivot .-> {_nid(target)}")

    lines.extend(
        [
            "    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px",
            "    classDef pivot fill:#bbdefb,stroke:#1565c0",
            "    classDef distractor fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 4",
        ]
    )
    for host in scenario.hosts:
        if host.critical:
            lines.append(f"    class {_nid(host.id)} critical")
        elif host.role == "pivot":
            lines.append(f"    class {_nid(host.id)} pivot")
        elif host.role == "distractor":
            lines.append(f"    class {_nid(host.id)} distractor")

    lines.append("```")
    return "\n".join(lines)


def pivot_graph_mermaid(scenario: Scenario) -> str:
    """Host-to-subnet pivot unlock graph."""
    lines = ["```mermaid", "flowchart LR"]
    pivot_hosts = scenario.ground_truth.get("pivot_hosts", {})
    for host_id, targets in sorted(pivot_hosts.items()):
        for target in targets:
            lines.append(f"    {_nid(host_id)}[{host_id}] -.->|pivot| {_nid(target)}[{target}]")
    if not pivot_hosts:
        lines.append("    none[No pivots defined]")
    lines.append("```")
    return "\n".join(lines)


def _action_label(step: OracleStep) -> str:
    if step.target_subnet:
        return f"{step.action}({step.target_subnet})"
    if step.target_host:
        return f"{step.action}({step.target_host})"
    return step.action


def oracle_attack_path_mermaid(scenario: Scenario) -> str:
    """Oracle reference path overlaid on topology (numbered edges)."""
    steps = derive_oracle_path(scenario)
    lines = ["```mermaid", "flowchart TB", "    attacker[Attacker]"]

    hosts_by_subnet: dict[str, list] = {}
    for host in scenario.hosts:
        hosts_by_subnet.setdefault(host.subnet, []).append(host)

    for subnet in scenario.subnets:
        sid = _nid(subnet.id)
        lines.append(f'    subgraph {sid} ["{subnet.id}"]')
        for host in sorted(hosts_by_subnet.get(subnet.id, []), key=lambda h: h.id):
            label = host.id + (" ★" if host.critical else "")
            lines.append(f'        {_nid(host.id)}["{label}"]')
        lines.append("    end")

    step_num = 0
    prev_node = "attacker"
    for step in steps:
        step_num += 1
        label = _action_label(step)
        if step.action == "stop":
            lines.append(f'    {prev_node} -->|"{step_num} {label}"| stop_node[STOP]')
            break
        if step.action in ("service_scan", "host_discovery", "subnet_discovery") and step.target_subnet:
            critical_in = [
                h for h in scenario.hosts if h.subnet == step.target_subnet and h.critical
            ]
            if critical_in and prev_node == _nid(step.target_subnet):
                tgt = _nid(critical_in[0].id)
            else:
                tgt = _nid(step.target_subnet)
            lines.append(f'    {prev_node} -->|"{step_num} {label}"| {tgt}')
            prev_node = tgt
        elif step.action == "pivot" and step.target_host:
            host = next((h for h in scenario.hosts if h.id == step.target_host), None)
            if host and host.pivot_targets:
                pivot_tgt = _nid(host.pivot_targets[0])
                lines.append(
                    f'    {_nid(step.target_host)} -->|"{step_num} {label}"| {pivot_tgt}'
                )
                prev_node = pivot_tgt

    lines.extend(
        [
            "    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px",
            "    classDef oracleEdge stroke:#2e7d32,stroke-width:2px",
        ]
    )
    for host in scenario.hosts:
        if host.critical:
            lines.append(f"    class {_nid(host.id)} critical")

    lines.append("```")
    return "\n".join(lines)


def build_topology_diagram_markdown(scenario: Scenario) -> str:
    """Full topology document: logical, pivot graph, oracle attack path."""
    steps = derive_oracle_path(scenario)
    oracle_table = [
        "| Step | Action | Cost |",
        "| ---- | ------ | ---- |",
    ]
    for i, step in enumerate(steps, 1):
        oracle_table.append(f"| {i} | `{_action_label(step)}` | {step.cost} |")

    budget_note = ""
    if scenario.benchmark and scenario.benchmark.expected_episode_length:
        opt = scenario.benchmark.expected_episode_length.optimal_actions
        budget_note = f"\nOptimal actions: **{opt}** | Budget: **{scenario.action_budget}**\n"

    return f"""# Topology — `{scenario.id}`

**{scenario.name}** — Mermaid diagrams (render in GitHub, VS Code, or Mermaid Live).

{budget_note}
## Logical topology

Hosts grouped by subnet. ★ = critical asset, ⇄ = pivot role, (dist) = distractor.

{logical_topology_mermaid(scenario)}

## Pivot graph

Which pivot hosts unlock which subnets.

{pivot_graph_mermaid(scenario)}

## Oracle attack path

Numbered edges show the reference optimal reconnaissance sequence.

{oracle_attack_path_mermaid(scenario)}

## Oracle step list

{chr(10).join(oracle_table)}
"""


def write_topology_diagram(
    scenario: Scenario,
    output_path: Path | str,
) -> Path:
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_topology_diagram_markdown(scenario), encoding="utf-8")
    return out


def write_topology_diagram_by_id(
    scenario_id: str,
    output_path: Path | str,
) -> Path:
    return write_topology_diagram(load_scenario_by_id(scenario_id), output_path)
