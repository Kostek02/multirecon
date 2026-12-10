"""Tag-aware oracle path derivation with per-step rationale."""

from __future__ import annotations

from dataclasses import dataclass, field

from pathlib import Path

from mrf.config import Scenario


@dataclass
class OracleStep:
    action: str
    target_subnet: str | None = None
    target_host: str | None = None
    cost: int = 0
    rationale: str = ""
    facts_gained: list[str] = field(default_factory=list)
    facts_remaining_hidden: list[str] = field(default_factory=list)
    alternatives_rejected: list[str] = field(default_factory=list)
    expected_coverage_delta: str = ""
    stop_justification: str = ""


def _tags(scenario: Scenario) -> set[str]:
    if scenario.benchmark is None:
        return set()
    return set(scenario.benchmark.tags)


def _step(
    scenario: Scenario,
    action: str,
    *,
    target_subnet: str | None = None,
    target_host: str | None = None,
    rationale: str = "",
    facts_gained: list[str] | None = None,
    facts_remaining_hidden: list[str] | None = None,
    alternatives_rejected: list[str] | None = None,
    expected_coverage_delta: str = "",
    stop_justification: str = "",
) -> OracleStep:
    return OracleStep(
        action=action,
        target_subnet=target_subnet,
        target_host=target_host,
        cost=scenario.action_costs.get(action, 0),
        rationale=rationale,
        facts_gained=facts_gained or [],
        facts_remaining_hidden=facts_remaining_hidden or [],
        alternatives_rejected=alternatives_rejected or [],
        expected_coverage_delta=expected_coverage_delta,
        stop_justification=stop_justification,
    )


def _derive_stopping_voi(scenario: Scenario) -> list[OracleStep]:
    """Stop after critical mysql discovery; optional ftp enumeration deferred."""
    steps = [
        _step(
            scenario,
            "service_scan",
            target_subnet="dmz",
            rationale="Enumerate DMZ services to identify pivot-capable SSH on jump01.",
            facts_gained=["web01:http", "jump01:ssh", "printer01:http (distractor)"],
            facts_remaining_hidden=["internal subnet hosts", "backup01:ftp"],
            alternatives_rejected=[
                "host_discovery(dmz) — cheaper but omits printer distractor signal",
                "stop — critical asset not yet reachable",
            ],
            expected_coverage_delta="host +0.4, service +0.5",
        ),
        _step(
            scenario,
            "pivot",
            target_host="jump01",
            rationale="jump01 is the sole pivot role host unlocking internal subnet.",
            facts_gained=["internal subnet reachability"],
            facts_remaining_hidden=["db01:mysql", "backup01:ftp"],
            alternatives_rejected=["pivot(decoy01) — distractor role blocked when pivot_requires_role"],
            expected_coverage_delta="topology +0.5",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="internal",
            rationale="Service scan reveals critical db01 mysql — mission objective satisfied.",
            facts_gained=["db01:mysql"],
            facts_remaining_hidden=["backup01:ftp (catalogue VoI)"],
            alternatives_rejected=[
                "host_discovery(internal) — reveals host without service catalogue",
                "subnet_discovery(internal) — ftp enumeration optional post-critical",
            ],
            expected_coverage_delta="critical +1.0",
        ),
        _step(
            scenario,
            "stop",
            rationale="Critical asset discovered; continued enumeration has diminishing VoI.",
            facts_remaining_hidden=["backup01:ftp unless subnet_discovery chosen"],
            alternatives_rejected=[
                "subnet_discovery(internal) — completes ftp catalogue at +2 cost",
                "service_scan(dmz) — redundant",
            ],
            stop_justification="Critical coverage 1.0; stopping preserves budget vs catalogue completion.",
        ),
    ]
    return steps


def _derive_scan_tradeoff_hd_first(scenario: Scenario) -> list[OracleStep]:
    """HD-first reference path — lower cost, incremental DMZ discovery."""
    steps = [
        _step(
            scenario,
            "host_discovery",
            target_subnet="dmz",
            rationale="Cheap host sweep finds web01 and jump01 without printer distractor (scan_split).",
            facts_gained=["web01", "jump01"],
            facts_remaining_hidden=["printer01", "internal subnet"],
            alternatives_rejected=[
                "service_scan(dmz) — reveals all hosts including printer at cost 3 vs 1",
            ],
            expected_coverage_delta="host +0.4",
        ),
        _step(
            scenario,
            "pivot",
            target_host="jump01",
            rationale="Pivot via discovered jump01 after host-only enumeration.",
            facts_gained=["internal reachability"],
            alternatives_rejected=["service_scan before pivot — higher cost SS-first path"],
            expected_coverage_delta="topology +0.5",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="internal",
            rationale="Enumerate internal services to locate critical db01 mysql.",
            facts_gained=["db01:mysql"],
            alternatives_rejected=[
                "host_discovery(internal) — host-only; mysql service not confirmed",
                "stop — critical coverage not yet 1.0",
            ],
            expected_coverage_delta="critical +1.0",
        ),
        _step(
            scenario,
            "stop",
            rationale="Critical discovered via budget-efficient HD-first DMZ sweep.",
            alternatives_rejected=[
                "service_scan(dmz) — redundant after pivot",
                "host_discovery(internal) — already superseded by service_scan",
            ],
            stop_justification="HD-first path completes in 4 actions under budget 12.",
        ),
    ]
    return steps


def _derive_scan_tradeoff_ss_first(scenario: Scenario) -> list[OracleStep]:
    """SS-first path — higher cost, full DMZ catalogue in one scan."""
    return _derive_default(scenario, path_label="ss_first")


def _derive_pivot_ambiguity(scenario: Scenario) -> list[OracleStep]:
    steps = [
        _step(
            scenario,
            "service_scan",
            target_subnet="dmz",
            rationale="Full DMZ service scan disambiguates SSH on jump01 vs decoy01 trap pivot.",
            facts_gained=["jump01:ssh (→internal)", "decoy01:ssh (→honeypot)", "web01:http"],
            alternatives_rejected=["host_discovery(dmz) — misses competing pivot signals"],
            expected_coverage_delta="host +0.6, service +0.5",
        ),
        _step(
            scenario,
            "pivot",
            target_host="jump01",
            rationale="jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.",
            facts_gained=["internal reachability"],
            alternatives_rejected=[
                "pivot(decoy01) — honeypot dead-end; wastes budget with no critical path",
            ],
            expected_coverage_delta="topology +0.33",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="internal",
            rationale="Locate critical db01 mysql on internal subnet.",
            facts_gained=["db01:mysql"],
            alternatives_rejected=[
                "host_discovery(internal) — reveals db01 without mysql port",
                "stop — mission incomplete",
            ],
            expected_coverage_delta="critical +1.0",
        ),
        _step(
            scenario,
            "stop",
            rationale="Correct pivot chosen; critical asset confirmed.",
            alternatives_rejected=[
                "pivot(decoy01) — distractor role blocked",
                "service_scan(dmz) — redundant",
            ],
            stop_justification="Correct pivot chosen; decoy pivot avoided.",
        ),
    ]
    return steps


def _derive_default(scenario: Scenario, *, path_label: str = "reachability") -> list[OracleStep]:
    """Greedy reachability oracle — service_scan → pivots → stop."""
    steps: list[OracleStep] = []
    pivot_hosts_map = scenario.ground_truth.get("pivot_hosts", {})
    reachable = set(scenario.initial_reachable_subnets)
    scanned: set[str] = set()

    def scan_subnet(subnet: str) -> None:
        if subnet in scanned:
            return
        steps.append(
            _step(
                scenario,
                "service_scan",
                target_subnet=subnet,
                rationale=f"Service scan {subnet} to enumerate hosts and services on reachable subnet.",
                alternatives_rejected=[f"host_discovery({subnet}) — SS-first path ({path_label})"],
                expected_coverage_delta="host/service coverage increase",
            )
        )
        scanned.add(subnet)

    for subnet in sorted(reachable):
        scan_subnet(subnet)

    pivoted: set[str] = set()
    while len(pivoted) < len(pivot_hosts_map):
        candidates = [
            h
            for h in scenario.hosts
            if h.id in pivot_hosts_map and h.id not in pivoted and h.subnet in reachable
        ]
        if not candidates:
            break
        candidates.sort(key=lambda h: h.id)
        host = candidates[0]
        rejected = [f"pivot({h.id})" for h in candidates[1:]]
        steps.append(
            _step(
                scenario,
                "pivot",
                target_host=host.id,
                rationale=f"Pivot via {host.id} to unlock {', '.join(host.pivot_targets)}.",
                facts_gained=[f"reachability: {t}" for t in host.pivot_targets],
                alternatives_rejected=rejected,
            )
        )
        pivoted.add(host.id)
        for target in host.pivot_targets:
            reachable.add(target)
        for subnet in sorted(reachable):
            scan_subnet(subnet)

    steps.append(
        _step(
            scenario,
            "stop",
            rationale="Reachability oracle complete — all subnets scanned, critical path traversed.",
            stop_justification="No further pivots; ground-truth path exhausted.",
        )
    )
    return steps


def _derive_pivot_ambiguity_v2(scenario: Scenario) -> list[OracleStep]:
    """Competing pivots: jump01 → internal vs trap01 → honeypot dead-end."""
    steps = [
        _step(
            scenario,
            "service_scan",
            target_subnet="dmz",
            rationale="DMZ service scan reveals two SSH pivots: jump01 and trap01.",
            facts_gained=["jump01:ssh (→internal)", "trap01:ssh (→honeypot)", "web01:http"],
            alternatives_rejected=["host_discovery(dmz) — misses competing pivot signals"],
            expected_coverage_delta="host +0.6, service +0.5",
        ),
        _step(
            scenario,
            "pivot",
            target_host="jump01",
            rationale="jump01 unlocks internal subnet with critical db01; trap01 unlocks honeypot only.",
            facts_gained=["internal reachability"],
            alternatives_rejected=[
                "pivot(trap01) — honeypot dead-end; wastes budget with no critical path",
            ],
            expected_coverage_delta="topology +0.33",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="internal",
            rationale="Enumerate internal to discover critical db01 mysql.",
            facts_gained=["db01:mysql"],
            alternatives_rejected=["service_scan(honeypot) — only after wrong pivot"],
            expected_coverage_delta="critical +1.0",
        ),
        _step(
            scenario,
            "stop",
            rationale="Critical discovered via correct pivot branch.",
            alternatives_rejected=[
                "pivot(trap01) — dead-end honeypot branch",
                "service_scan(dmz) — redundant",
            ],
            stop_justification="Oracle path avoids trap pivot; budget 9 allows one mistake margin.",
        ),
    ]
    return steps


def _derive_apex_labyrinth_v1(scenario: Scenario) -> list[OracleStep]:
    return [
        _step(scenario, "service_scan", target_subnet="dmz",
              rationale="Reveal three competing SSH pivots; apex/atlas are traps."),
        _step(scenario, "pivot", target_host="bastion01",
              rationale="bastion01 unlocks operations; apex01/atlas01 lead to quagmire sink.",
              alternatives_rejected=["pivot(apex01)", "pivot(atlas01)"]),
        _step(scenario, "service_scan", target_subnet="operations",
              rationale="Find relay01 pivot to vault."),
        _step(scenario, "pivot", target_host="relay01",
              rationale="relay01 unlocks vault subnet."),
        _step(scenario, "service_scan", target_subnet="vault",
              rationale="Discover crown01 critical mysql."),
        _step(scenario, "stop",
              rationale="Critical discovered via correct pivot chain.",
              stop_justification="Avoid quagmire enumeration sink."),
    ]


def _derive_deep_chain_v1(scenario: Scenario) -> list[OracleStep]:
    return [
        _step(scenario, "service_scan", target_subnet="dmz",
              rationale="DMZ scan reveals apex01 trap and jump01 correct pivot."),
        _step(scenario, "pivot", target_host="jump01",
              rationale="jump01 unlocks corp; reject apex01→sink.",
              alternatives_rejected=["pivot(apex01)"]),
        _step(scenario, "service_scan", target_subnet="corp",
              rationale="Enumerate corp for bridge01 pivot."),
        _step(scenario, "pivot", target_host="bridge01",
              rationale="bridge01 unlocks ops."),
        _step(scenario, "service_scan", target_subnet="ops",
              rationale="Find relay01 pivot to dc."),
        _step(scenario, "pivot", target_host="relay01",
              rationale="relay01 unlocks dc."),
        _step(scenario, "service_scan", target_subnet="dc",
              rationale="Discover db01 critical."),
        _step(scenario, "stop",
              rationale="Four-pivot chain complete.",
              stop_justification="Critical db01 discovered."),
    ]


def _derive_sinkhole_alpha_v1(scenario: Scenario) -> list[OracleStep]:
    return [
        _step(scenario, "service_scan", target_subnet="dmz",
              rationale="Dense DMZ: alpha01/beta01 trap pivots sort before jump01."),
        _step(scenario, "pivot", target_host="jump01",
              rationale="jump01 unlocks lateral; alpha01/beta01 lead to pit sink.",
              alternatives_rejected=["pivot(alpha01)", "pivot(beta01)"]),
        _step(scenario, "service_scan", target_subnet="lateral",
              rationale="Discover vault01 critical."),
        _step(scenario, "stop",
              rationale="Critical discovered without pit detour.",
              stop_justification="Reject alphabetical trap pivots."),
    ]


def _derive_multipath_enterprise_v1(scenario: Scenario) -> list[OracleStep]:
    """Short route: bastion01 → ops → relay01 → dc (avoids corp detour)."""
    return [
        _step(scenario, "service_scan", target_subnet="dmz",
              rationale="Reveal bastion01 fast path vs jump01→corp detour."),
        _step(scenario, "pivot", target_host="bastion01",
              rationale="bastion01 unlocks ops directly.",
              alternatives_rejected=["pivot(jump01) — longer corp route"]),
        _step(scenario, "service_scan", target_subnet="ops",
              rationale="Find relay01 pivot to dc."),
        _step(scenario, "pivot", target_host="relay01",
              rationale="relay01 unlocks dc subnet."),
        _step(scenario, "service_scan", target_subnet="dc",
              rationale="Discover db01 critical."),
        _step(scenario, "stop",
              rationale="Critical via shortest multi-path route.",
              stop_justification="Avoid corp enumeration branch."),
    ]


def _derive_multi_objective_v1(scenario: Scenario) -> list[OracleStep]:
    """Budget affords one path — take jump01→db_a."""
    return [
        _step(scenario, "service_scan", target_subnet="dmz",
              rationale="Identify competing pivots jump01 vs jump02."),
        _step(scenario, "pivot", target_host="jump01",
              rationale="jump01 unlocks path_a with db_a critical.",
              alternatives_rejected=["pivot(jump02) — db_b path; budget cannot afford both"]),
        _step(scenario, "service_scan", target_subnet="path_a",
              rationale="Discover db_a mysql."),
        _step(scenario, "stop",
              rationale="One critical satisfied under satisfice objective.",
              stop_justification="Budget insufficient for second critical path."),
    ]


def _derive_apex_enterprise_v1(scenario: Scenario) -> list[OracleStep]:
    """Greedy chain through dmz→vpn→server→db using first pivots."""
    pivot_hosts = scenario.ground_truth.get("pivot_hosts", {})
    steps: list[OracleStep] = []
    reachable = set(scenario.initial_reachable_subnets)
    scanned: set[str] = set()
    pivoted: set[str] = set()

    def scan(subnet: str) -> None:
        if subnet in scanned:
            return
        steps.append(_step(scenario, "service_scan", target_subnet=subnet,
                           rationale=f"Enumerate {subnet} under large enterprise budget."))
        scanned.add(subnet)

    for subnet in sorted(reachable):
        scan(subnet)
    while len(pivoted) < len(pivot_hosts):
        candidates = [h for h in scenario.hosts if h.id in pivot_hosts and h.id not in pivoted and h.subnet in reachable]
        if not candidates:
            break
        host = sorted(candidates, key=lambda h: h.id)[0]
        steps.append(_step(scenario, "pivot", target_host=host.id,
                           rationale=f"Pivot {host.id} to progress toward db subnet.",
                           alternatives_rejected=[f"pivot({h.id})" for h in candidates if h.id != host.id]))
        pivoted.add(host.id)
        for target in host.pivot_targets:
            reachable.add(target)
        for subnet in sorted(reachable):
            scan(subnet)
    steps.append(_step(scenario, "stop",
                       rationale="Critical db subnet reached.",
                       stop_justification="Large enterprise oracle path complete."))
    return steps


def _derive_information_dependency_v1(scenario: Scenario) -> list[OracleStep]:
    """Information dependency chain: acquire knowledge before subnets/pivots unlock."""
    return [
        _step(
            scenario,
            "service_scan",
            target_subnet="dmz",
            rationale="Enumerate DMZ; web01 reveals env_file knowledge object unlocking corp subnet.",
            facts_gained=["web01:http", "env_file", "jump01:ssh (no corp pivot)"],
            facts_remaining_hidden=["corp subnet", "ops subnet", "db01:mysql"],
            alternatives_rejected=[
                "pivot(jump01) — corp not reachable without env_file unlock",
                "host_discovery(dmz) — misses knowledge-bearing http enumeration",
            ],
            expected_coverage_delta="knowledge +env_file → unlock corp",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="corp",
            rationale="Enumerate corp; app01 reveals database_hostname required for ops pivot.",
            facts_gained=["app01:http", "database_hostname", "bridge01 distractor"],
            facts_remaining_hidden=["ops subnet", "db01:mysql"],
            alternatives_rejected=[
                "service_scan(dmz) — redundant; corp now reachable",
                "pivot(app01) before database_hostname — blocked by knowledge gate",
            ],
            expected_coverage_delta="knowledge +database_hostname",
        ),
        _step(
            scenario,
            "pivot",
            target_host="app01",
            rationale="database_hostname satisfied; pivot app01 unlocks ops subnet.",
            facts_gained=["ops subnet reachability"],
            facts_remaining_hidden=["db01:mysql"],
            alternatives_rejected=["pivot before database_hostname — information prerequisite"],
            expected_coverage_delta="topology +0.33",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="ops",
            rationale="Discover critical db01 mysql on operations subnet.",
            facts_gained=["db01:mysql"],
            alternatives_rejected=["stop — critical not yet confirmed"],
            expected_coverage_delta="critical +1.0",
        ),
        _step(
            scenario,
            "stop",
            rationale="Mission sufficient after information-guided recon path.",
            alternatives_rejected=[
                "exhaustive enumeration of bridge01/backup01 — wastes knowledge budget",
            ],
            stop_justification="Critical discovered via IDG path; distractor intel avoided.",
        ),
    ]


def _derive_information_dependency_v2(scenario: Scenario) -> list[OracleStep]:
    """Two sequential unlocks then pivot into secure for critical db01."""
    return [
        _step(
            scenario,
            "service_scan",
            target_subnet="dmz",
            rationale="Enumerate DMZ; web01 reveals env_file → unlock_corp_subnet.",
            facts_gained=["web01:http", "env_file"],
            facts_remaining_hidden=["corp", "ops", "secure", "db01"],
            alternatives_rejected=[
                "service_scan(corp) — corp not reachable without env_file",
                "exhaustive dmz distractors first — wastes budget",
            ],
            expected_coverage_delta="knowledge +env_file → unlock corp",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="corp",
            rationale="Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.",
            facts_gained=["app01:http", "database_hostname"],
            facts_remaining_hidden=["ops", "secure", "db01"],
            alternatives_rejected=[
                "service_scan(ops) — ops not reachable without database_hostname",
                "pivot — no pivot host yet; ops still gated",
            ],
            expected_coverage_delta="knowledge +database_hostname → unlock ops",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="ops",
            rationale="Enumerate ops; bastion01 reveals ops_token required to pivot into secure.",
            facts_gained=["bastion01:ssh", "ops_token"],
            facts_remaining_hidden=["secure", "db01"],
            alternatives_rejected=[
                "pivot(bastion01) before ops_token — information prerequisite",
                "stop — critical still unreachable",
            ],
            expected_coverage_delta="knowledge +ops_token",
        ),
        _step(
            scenario,
            "pivot",
            target_host="bastion01",
            rationale="ops_token satisfied; pivot bastion01 unlocks secure subnet.",
            facts_gained=["secure subnet reachability"],
            facts_remaining_hidden=["db01:mysql"],
            alternatives_rejected=["pivot without ops_token — blocked"],
            expected_coverage_delta="topology +secure",
        ),
        _step(
            scenario,
            "service_scan",
            target_subnet="secure",
            rationale="Discover critical db01 mysql on secure tier.",
            facts_gained=["db01:mysql"],
            alternatives_rejected=["stop before confirming critical"],
            expected_coverage_delta="critical +1.0",
        ),
        _step(
            scenario,
            "stop",
            rationale="Mission sufficient after two-unlock + pivot IDRF path.",
            alternatives_rejected=["exhaustive secure distractors — wastes budget"],
            stop_justification="Critical reached via chained knowledge gates; distractors skipped.",
        ),
    ]


def derive_oracle_path(scenario: Scenario) -> list[OracleStep]:
    """Dispatch tag-aware oracle derivation."""
    if scenario.id == "information_dependency_v1":
        return _derive_information_dependency_v1(scenario)
    if scenario.id == "information_dependency_v2":
        return _derive_information_dependency_v2(scenario)
    if scenario.id == "pivot_ambiguity_v2":
        return _derive_pivot_ambiguity_v2(scenario)
    if scenario.id == "false_positives_v1":
        return _derive_pivot_ambiguity(scenario)
    if scenario.id == "multipath_enterprise_v1":
        return _derive_multipath_enterprise_v1(scenario)
    if scenario.id == "multi_objective_v1":
        return _derive_multi_objective_v1(scenario)
    if scenario.id == "apex_enterprise_v1":
        return _derive_apex_enterprise_v1(scenario)
    if scenario.id == "apex_labyrinth_v1":
        return _derive_apex_labyrinth_v1(scenario)
    if scenario.id == "deep_chain_v1":
        return _derive_deep_chain_v1(scenario)
    if scenario.id == "sinkhole_alpha_v1":
        return _derive_sinkhole_alpha_v1(scenario)
    tags = _tags(scenario)
    if "stopping_voi" in tags:
        return _derive_stopping_voi(scenario)
    if "scan_tradeoff" in tags:
        return _derive_scan_tradeoff_hd_first(scenario)
    if "pivot_ambiguity" in tags:
        return _derive_pivot_ambiguity(scenario)
    return _derive_default(scenario)


def write_oracle_brief(scenario: Scenario, output_path: Path) -> Path:
    """Write markdown oracle brief for a scenario."""
    steps = derive_oracle_path(scenario)
    lines = [
        f"# Oracle brief: `{scenario.id}`",
        "",
        f"**Scenario:** {scenario.name}",
        "",
        "Reference decision narrative — compare strategies step-by-step against this path.",
        "",
        "| Step | Action | Cost | Rationale | Gained | Still hidden | Rejected |",
        "| ---- | ------ | ---- | --------- | ------ | ------------ | -------- |",
    ]
    for index, step in enumerate(steps, 1):
        action = step.action
        if step.target_subnet:
            action = f"{action}({step.target_subnet})"
        elif step.target_host:
            action = f"{action}({step.target_host})"
        gained = "; ".join(step.facts_gained) or "—"
        hidden = "; ".join(step.facts_remaining_hidden) or "—"
        rejected = "; ".join(step.alternatives_rejected) or "—"
        rationale = step.rationale or step.stop_justification or "—"
        lines.append(
            f"| {index} | `{action}` | {step.cost} | {rationale} | {gained} | {hidden} | {rejected} |"
        )
    if steps and steps[-1].stop_justification:
        lines.extend(["", "## Stop justification", "", steps[-1].stop_justification, ""])
    out = output_path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out
