"""Static benchmark QA and live range probes.

Checks performed: solvability, pivot consistency, fixture coverage, distractor efficacy,
budget band (training tier), action-phase mapping, reward-independence note, fixture manifest
SHA match, benchmark metadata, topology-design consistency.
Tier B (--live): Docker health + nmap probe via ``validate_live_deployment``.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path

from envs.action import Action, ActionType
from envs.state import EnvState
from mrf.config import Scenario, load_scenario_by_id
from mrf.logging.provenance import file_sha256, nmap_version

ACTION_PTES_PHASES = {
    "host_discovery": "PTES Intelligence Gathering / MITRE TA0043 Active Scan",
    "service_scan": "PTES Vulnerability Analysis / MITRE TA0007 Discovery",
    "subnet_discovery": "PTES Discovery / network enumeration",
    "pivot": "Lateral movement planning (abstract unlock; D006)",
    "stop": "Reconnaissance termination (strategy decision)",
}


@dataclass
class ValidationIssue:
    level: str  # error | warning
    code: str
    message: str


from mrf.benchmark.oracle_derive import OracleStep, derive_oracle_path, write_oracle_brief


@dataclass
class BenchmarkValidationResult:
    scenario_id: str
    passed: bool
    oracle_path: list[OracleStep] = field(default_factory=list)
    expected_action_cost: int = 0
    issues: list[ValidationIssue] = field(default_factory=list)
    live_probe: LiveProbeResult | None = None

    @property
    def errors(self) -> list[ValidationIssue]:
        return [i for i in self.issues if i.level == "error"]

    @property
    def warnings(self) -> list[ValidationIssue]:
        return [i for i in self.issues if i.level == "warning"]


@dataclass(frozen=True)
class LiveProbeResult:
    """Outcome of a live Nmap connectivity probe against the first scan range."""

    passed: bool
    nmap_version: str
    subnet: str | None
    scan_range: str | None
    host_count: int
    message: str


def _check_oracle_rationale(scenario: Scenario, oracle: list[OracleStep], issues: list[ValidationIssue]) -> None:
    """Require rationale fields for validated offline+ scenarios."""
    if scenario.benchmark is None:
        return
    if scenario.benchmark.validation_status == "draft":
        return
    for index, step in enumerate(oracle, 1):
        if not step.rationale and not step.stop_justification:
            issues.append(
                ValidationIssue(
                    "error",
                    "oracle_rationale_missing",
                    f"oracle step {index} ({step.action}) missing rationale and stop_justification",
                )
            )
        if step.action != "stop" and not step.alternatives_rejected:
            issues.append(
                ValidationIssue(
                    "warning",
                    "oracle_alternatives_missing",
                    f"oracle step {index} ({step.action}) has no alternatives_rejected",
                )
            )


def _derive_oracle_path(scenario: Scenario) -> list[OracleStep]:
    """Derive a reference reconnaissance path from ground truth."""
    return derive_oracle_path(scenario)


def _check_solvability(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    """Static reachability including IDRF unlocks and pivot knowledge prerequisites."""
    reachable = set(scenario.initial_reachable_subnets)
    acquired: set[str] = set()

    changed = True
    while changed:
        changed = False
        for host in scenario.hosts:
            if host.subnet not in reachable:
                continue
            for obj_id in host.knowledge_objects:
                if obj_id not in acquired:
                    acquired.add(obj_id)
                    changed = True

        for unlock in scenario.information_unlocks:
            if not all(req in acquired for req in unlock.requires):
                continue
            for subnet_id in unlock.effects.reachable_subnets:
                if subnet_id not in reachable:
                    reachable.add(subnet_id)
                    changed = True

        for host in scenario.hosts:
            if host.subnet not in reachable or not host.pivot_targets:
                continue
            prereq_spec = host.information_prerequisites
            prereq = prereq_spec.knowledge_objects if prereq_spec is not None else ()
            if prereq and not all(k in acquired for k in prereq):
                continue
            for target in host.pivot_targets:
                if target not in reachable:
                    reachable.add(target)
                    changed = True

    for asset in scenario.critical_assets:
        host = scenario.hosts_by_id.get(asset)
        if host is None:
            issues.append(ValidationIssue("error", "missing_critical", f"critical asset unknown: {asset}"))
            continue
        if host.subnet not in reachable:
            issues.append(
                ValidationIssue(
                    "error",
                    "unsolvable",
                    f"critical asset {asset} on subnet {host.subnet} unreachable from initial position",
                )
            )


def _check_pivot_consistency(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    pivot_hosts = scenario.ground_truth.get("pivot_hosts", {})
    for host in scenario.hosts:
        if host.pivot_targets and host.id not in pivot_hosts:
            issues.append(
                ValidationIssue(
                    "error",
                    "pivot_ground_truth",
                    f"host {host.id} has pivot_targets but missing from ground_truth.pivot_hosts",
                )
            )
        if host.id in pivot_hosts and not host.pivot_targets:
            issues.append(
                ValidationIssue(
                    "error",
                    "pivot_metadata",
                    f"ground_truth lists pivot for {host.id} but host has no pivot_targets",
                )
            )


def _check_fixture_coverage(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    if not scenario.fixture_map:
        issues.append(ValidationIssue("warning", "no_fixtures", "no offline fixtures declared"))
        return

    scan_subnets = set(scenario.ground_truth.get("scan_ranges", {}).keys())
    required_actions = ("service_scan",)
    if scenario.benchmark and scenario.benchmark.tier in ("training", "evaluation"):
        required_actions = ("host_discovery", "service_scan", "subnet_discovery")

    for subnet in scan_subnets:
        for action_type in required_actions:
            if (action_type, subnet) not in scenario.fixture_map:
                issues.append(
                    ValidationIssue(
                        "error",
                        "fixture_missing",
                        f"no {action_type} fixture for subnet {subnet}",
                    )
                )


def _check_scan_semantics_fixtures(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    if scenario.scan_semantics != "distinct":
        return
    scan_subnets = set(scenario.ground_truth.get("scan_ranges", {}).keys())
    for subnet in scan_subnets:
        discovery = scenario.fixture_map.get(("host_discovery", subnet))
        service = scenario.fixture_map.get(("service_scan", subnet))
        if discovery and service and discovery == service:
            level = "error" if scenario.benchmark and scenario.benchmark.tier in (
                "training",
                "evaluation",
            ) else "warning"
            issues.append(
                ValidationIssue(
                    level,
                    "scan_semantics_collapsed",
                    f"host_discovery and service_scan share fixture on {subnet}",
                )
            )


def _check_distractor_efficacy(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    distractors = [h for h in scenario.hosts if h.role == "distractor"]
    if not distractors:
        return

    tier = scenario.benchmark.tier if scenario.benchmark else "validation"
    level = "error" if tier in ("training", "evaluation") else "warning"

    if scenario.scan_semantics == "distinct":
        for subnet in scenario.initial_reachable_subnets:
            subnet_distractors = [h for h in distractors if h.subnet == subnet]
            if not subnet_distractors:
                continue
            hd = scenario.fixture_map.get(("host_discovery", subnet))
            ss = scenario.fixture_map.get(("service_scan", subnet))
            if hd and ss and hd == ss:
                issues.append(
                    ValidationIssue(
                        level,
                        "distractor_ineffective",
                        f"distinct scan_semantics but host_discovery and service_scan share fixture on {subnet}",
                    )
                )
        return

    dmz_hosts = [h for h in scenario.hosts if h.subnet in scenario.initial_reachable_subnets]
    if len(distractors) > 0 and len(dmz_hosts) <= 3:
        scan_ranges = scenario.ground_truth.get("scan_ranges", {})
        for subnet in scenario.initial_reachable_subnets:
            rng = scan_ranges.get(subnet, "")
            if "-" in rng or "/" in rng:
                issues.append(
                    ValidationIssue(
                        level,
                        "distractor_ineffective",
                        f"distractor host(s) present but subnet scan {subnet} ({rng}) likely reveals all hosts atomically",
                    )
                )


def _check_budget_band(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    """Training-tier: oracle action cost should consume 25–75% of action budget."""
    if scenario.benchmark is None or scenario.benchmark.tier != "training":
        return
    oracle = _derive_oracle_path(scenario)
    expected_cost = sum(step.cost for step in oracle)
    if scenario.action_budget <= 0:
        return
    fraction = expected_cost / scenario.action_budget
    if fraction < 0.25 or fraction > 0.75:
        issues.append(
            ValidationIssue(
                "error",
                "budget_band_violation",
                f"oracle cost {expected_cost} is {fraction:.0%} of budget {scenario.action_budget} "
                "(required 25–75% for training tier)",
            )
        )


def _check_action_phase_mapping(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    """Warn if scenario action catalogue is missing required reconnaissance phases."""
    for action in ACTION_PTES_PHASES:
        if action not in scenario.action_costs:
            issues.append(
                ValidationIssue(
                    "error",
                    "action_phase_missing",
                    f"action {action!r} missing from action_costs (PTES phase mapping incomplete)",
                )
            )


def _check_reward_independence(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    """Document that reward weights are training signal only — not evaluation DVs."""
    issues.append(
        ValidationIssue(
            "warning",
            "reward_independence_note",
            "reward_weights shape RL training signal only; evaluation DVs (coverage, steps, efficiency) "
            "are computed from knowledge state vs ground truth — do not tune weights to flip H3",
        )
    )


def _check_fixture_manifest_sha(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    if scenario.fixtures_dir is None:
        return
    manifest_path = scenario.fixtures_dir / "manifest.json"
    if not manifest_path.is_file():
        return
    tier = scenario.benchmark.tier if scenario.benchmark else "validation"
    level = "error" if tier in ("training", "validation") else "warning"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return
    recorded = manifest.get("scenario_sha256")
    if not recorded or recorded in ("bootstrap", "pending"):
        issues.append(
            ValidationIssue(
                level,
                "fixture_manifest_sha_missing",
                "fixtures/manifest.json missing scenario_sha256 (run mrf-benchmark refresh-registry)",
            )
        )
        return
    actual = file_sha256(scenario.path)
    if recorded != actual:
        issues.append(
            ValidationIssue(
                level,
                "fixture_manifest_sha_mismatch",
                f"fixtures/manifest.json scenario_sha256 {recorded[:12]}… != scenario file {actual[:12]}…",
            )
        )


def _check_benchmark_metadata(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    if scenario.benchmark is None:
        issues.append(ValidationIssue("warning", "no_benchmark_meta", "scenario.benchmark block missing"))
        return
    if not scenario.benchmark.learning_objectives:
        issues.append(ValidationIssue("warning", "no_learning_objectives", "benchmark.learning_objectives empty"))


def _check_fixture_manifest(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    if scenario.fixtures_dir is None:
        return
    manifest_path = scenario.fixtures_dir / "manifest.json"
    if not manifest_path.is_file():
        issues.append(ValidationIssue("warning", "no_fixture_manifest", "fixtures/manifest.json missing"))
        return
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        issues.append(ValidationIssue("warning", "invalid_fixture_manifest", "fixtures/manifest.json is not valid JSON"))
        return
    for entry in manifest.get("captures", []):
        if not entry.get("nmap_version"):
            issues.append(
                ValidationIssue(
                    "warning",
                    "synthetic_fixture_manifest",
                    f"fixture {entry.get('file', '?')} missing nmap_version in manifest (synthetic/bootstrap)",
                )
            )
    _check_fixture_manifest_sha(scenario, issues)


def _check_topology_design_consistency(scenario: Scenario, issues: list[ValidationIssue]) -> None:
    """Warn when design docs promise alternative routes but YAML implements a linear pivot chain."""
    if scenario.benchmark is None:
        return
    objectives_text = " ".join(scenario.benchmark.learning_objectives).lower()
    if "alternative" not in objectives_text and "route" not in objectives_text:
        return
    pivot_hosts = scenario.ground_truth.get("pivot_hosts", {})
    has_branching = any(len(targets) > 1 for targets in pivot_hosts.values())
    if pivot_hosts and not has_branching:
        issues.append(
            ValidationIssue(
                "warning",
                "topology_linear_only",
                "learning objectives mention alternative routes but pivot graph is a linear chain",
            )
        )


def validate_benchmark(scenario: Scenario) -> BenchmarkValidationResult:
    """Run Tier A static validation on a scenario."""
    issues: list[ValidationIssue] = []
    _check_solvability(scenario, issues)
    _check_pivot_consistency(scenario, issues)
    _check_fixture_coverage(scenario, issues)
    _check_scan_semantics_fixtures(scenario, issues)
    _check_distractor_efficacy(scenario, issues)
    _check_budget_band(scenario, issues)
    _check_action_phase_mapping(scenario, issues)
    _check_reward_independence(scenario, issues)
    _check_benchmark_metadata(scenario, issues)
    _check_fixture_manifest(scenario, issues)
    _check_topology_design_consistency(scenario, issues)

    oracle = _derive_oracle_path(scenario)
    _check_oracle_rationale(scenario, oracle, issues)
    expected_cost = sum(step.cost for step in oracle)

    if scenario.benchmark and scenario.benchmark.expected_episode_length:
        optimal = scenario.benchmark.expected_episode_length.optimal_actions
        oracle_actions = len(oracle)
        if oracle_actions != optimal:
            issues.append(
                ValidationIssue(
                    "warning",
                    "oracle_length_mismatch",
                    f"derived oracle has {oracle_actions} actions but benchmark expects {optimal}",
                )
            )

    passed = not any(i.level == "error" for i in issues)
    return BenchmarkValidationResult(
        scenario_id=scenario.id,
        passed=passed,
        oracle_path=oracle,
        expected_action_cost=expected_cost,
        issues=issues,
    )


def validate_live_deployment(scenario: Scenario) -> tuple[list[ValidationIssue], LiveProbeResult | None]:
    """Tier B: Docker health, Nmap on PATH, and live scan probe."""
    from mrf.scenario.docker import ScenarioDocker

    issues: list[ValidationIssue] = []
    docker = ScenarioDocker(scenario)
    health = docker.healthcheck()
    if not health.healthy:
        issues.append(
            ValidationIssue(
                "error",
                "deploy_unhealthy",
                f"containers not healthy: {', '.join(health.failures)}",
            )
        )
        return issues, None

    if shutil.which("nmap") is None:
        issues.append(
            ValidationIssue(
                "error",
                "nmap_missing",
                "nmap not found on PATH; install nmap on the attacker platform",
            )
        )
        return issues, None

    probe = probe_live_range(scenario)
    if not probe.passed:
        issues.append(
            ValidationIssue(
                "error",
                "live_probe_failed",
                probe.message,
            )
        )
    return issues, probe


def probe_live_range(scenario: Scenario) -> LiveProbeResult:
    """Run a live service scan on the first scenario scan range; require ≥1 parsed host."""
    ver = nmap_version()
    if shutil.which("nmap") is None:
        return LiveProbeResult(
            passed=False,
            nmap_version=ver,
            subnet=None,
            scan_range=None,
            host_count=0,
            message="nmap not found on PATH",
        )

    scan_ranges = scenario.ground_truth.get("scan_ranges", {})
    if not scan_ranges:
        return LiveProbeResult(
            passed=False,
            nmap_version=ver,
            subnet=None,
            scan_range=None,
            host_count=0,
            message="scenario has no scan_ranges in ground_truth",
        )

    subnet = sorted(scan_ranges.keys())[0]
    target_range = str(scan_ranges[subnet])

    from mrf.executor.nmap import LiveNmapBackend

    backend = LiveNmapBackend.default()
    state = EnvState.initial(scenario)
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet=subnet)
    scan_result = backend.scan(action, scenario, state)
    host_count = len(scan_result.parsed_hosts) if scan_result and scan_result.parsed_hosts else 0

    if host_count < 1:
        return LiveProbeResult(
            passed=False,
            nmap_version=ver,
            subnet=subnet,
            scan_range=target_range,
            host_count=0,
            message=(
                f"probe service_scan({subnet}) on {target_range} returned no hosts; "
                "run mrf-reset, verify Kali↔Docker routing (see implementation_details.md)"
            ),
        )

    return LiveProbeResult(
        passed=True,
        nmap_version=ver,
        subnet=subnet,
        scan_range=target_range,
        host_count=host_count,
        message="live probe ok",
    )


def validate_protocol_conformance(protocol_path: Path | str) -> list[ValidationIssue]:
    """Check scenario and checkpoint SHAs against confirmatory protocol YAML."""
    import yaml

    path = Path(protocol_path).resolve()
    if not path.is_file():
        return [ValidationIssue("error", "protocol_missing", f"protocol not found: {path}")]

    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    protocol = raw.get("protocol", raw)
    issues: list[ValidationIssue] = []

    frozen = protocol.get("frozen_artefacts", {})
    for sid, spec in frozen.get("scenarios", {}).items():
        expected_sha = spec.get("sha256")
        if not expected_sha or expected_sha == "TBD":
            issues.append(ValidationIssue("error", "protocol_scenario_sha_tbd", f"{sid} sha256 not frozen in protocol"))
            continue
        try:
            scenario = load_scenario_by_id(sid)
        except Exception as exc:
            issues.append(ValidationIssue("error", "protocol_scenario_missing", f"{sid}: {exc}"))
            continue
        actual = file_sha256(scenario.path)
        if actual != expected_sha:
            issues.append(
                ValidationIssue(
                    "error",
                    "protocol_scenario_sha_mismatch",
                    f"{sid}: protocol {expected_sha[:12]}… != current {actual[:12]}…",
                )
            )

    ckpt_spec = frozen.get("checkpoint", {})
    ckpt_path_raw = ckpt_spec.get("path")
    ckpt_sha = ckpt_spec.get("sha256")
    if ckpt_path_raw and ckpt_sha and ckpt_sha != "TBD":
        ckpt_path = (_REPO_ROOT / ckpt_path_raw).resolve() if not Path(ckpt_path_raw).is_absolute() else Path(ckpt_path_raw)
        if not ckpt_path.is_file():
            issues.append(ValidationIssue("error", "protocol_checkpoint_missing", f"checkpoint not found: {ckpt_path}"))
        elif file_sha256(ckpt_path) != ckpt_sha:
            issues.append(ValidationIssue("error", "protocol_checkpoint_sha_mismatch", "checkpoint SHA256 mismatch"))

    train_spec = frozen.get("training_config", {})
    train_path_raw = train_spec.get("path")
    train_sha = train_spec.get("sha256")
    if train_path_raw:
        train_path = (_REPO_ROOT / train_path_raw).resolve() if not Path(train_path_raw).is_absolute() else Path(train_path_raw)
        if not train_path.is_file():
            issues.append(ValidationIssue("error", "protocol_training_config_missing", f"training config not found: {train_path}"))
        elif train_sha and train_sha != "TBD" and file_sha256(train_path) != train_sha:
            issues.append(
                ValidationIssue(
                    "error",
                    "protocol_training_config_sha_mismatch",
                    "training config SHA256 mismatch",
                )
            )

    return issues


_REPO_ROOT = Path(__file__).resolve().parents[2]


def write_validation_report(result: BenchmarkValidationResult, output_path: Path) -> Path:
    """Write markdown validation report."""
    lines = [
        f"# Benchmark validation: `{result.scenario_id}`",
        "",
        f"- **Passed:** {result.passed}",
        f"- **Expected action cost (oracle):** {result.expected_action_cost}",
        "",
        "## Oracle path",
        "",
    ]
    for i, step in enumerate(result.oracle_path, 1):
        target = step.target_subnet or step.target_host or "—"
        lines.append(f"{i}. `{step.action}` → {target} (cost {step.cost})")
        if step.rationale:
            lines.append(f"   - *Rationale:* {step.rationale}")
        if step.alternatives_rejected:
            lines.append(f"   - *Rejected:* {'; '.join(step.alternatives_rejected)}")

    if result.live_probe is not None:
        probe = result.live_probe
        lines.extend(
            [
                "",
                "## Live probe",
                "",
                f"- **Passed:** {probe.passed}",
                f"- **Nmap version:** {probe.nmap_version}",
                f"- **Subnet:** {probe.subnet or '—'}",
                f"- **Scan range:** {probe.scan_range or '—'}",
                f"- **Hosts parsed:** {probe.host_count}",
                f"- **Message:** {probe.message}",
            ]
        )

    if result.errors:
        lines.extend(["", "## Errors", ""])
        for issue in result.errors:
            lines.append(f"- **{issue.code}:** {issue.message}")

    if result.warnings:
        lines.extend(["", "## Warnings", ""])
        for issue in result.warnings:
            lines.append(f"- **{issue.code}:** {issue.message}")

    if not result.errors and not result.warnings:
        lines.extend(["", "No issues found.", ""])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output_path
