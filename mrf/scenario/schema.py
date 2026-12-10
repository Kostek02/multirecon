"""Typed models for benchmark YAML — canonical instance truth for each scenario."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REQUIRED_ACTIONS = (
    "host_discovery",
    "service_scan",
    "subnet_discovery",
    "pivot",
    "stop",
)

REQUIRED_REWARD_WEIGHTS = (
    "new_host",
    "new_service",
    "new_subnet",
    "pivot_unlock",
    "redundancy_penalty",
)

VALID_BENCHMARK_TIERS = frozenset({"validation", "training", "evaluation"})
VALID_VALIDATION_STATUSES = frozenset({"draft", "validated_offline", "validated_live"})
VALID_SCAN_SEMANTICS = frozenset({"legacy", "distinct"})
VALID_KNOWLEDGE_REVEAL_ON = frozenset({"service_scan"})


class ScenarioValidationError(ValueError):
    """Raised when scenario YAML fails schema validation."""


@dataclass(frozen=True)
class HostService:
    name: str
    port: int


@dataclass(frozen=True)
class KnowledgeObjectSpec:
    """Authored reconnaissance artefact revealed by scan actions (IDRF)."""

    id: str
    reveal_on: str = "service_scan"


@dataclass(frozen=True)
class InformationPrerequisite:
    """Knowledge gates — required facts before an action or unlock."""

    knowledge_objects: tuple[str, ...] = ()
    services: tuple[str, ...] = ()


@dataclass(frozen=True)
class KnowledgeUnlockEffects:
    """Reconnaissance opportunities opened by acquired information."""

    reachable_subnets: tuple[str, ...] = ()
    pivot_hosts: tuple[str, ...] = ()


@dataclass(frozen=True)
class InformationUnlock:
    """Knowledge gate: acquiring information unlocks future recon opportunities."""

    id: str
    requires: tuple[str, ...]
    effects: KnowledgeUnlockEffects


@dataclass(frozen=True)
class HostSpec:
    id: str
    hostname: str
    container: str
    ip: str
    subnet: str
    role: str
    services: tuple[HostService, ...]
    misconfigurations: tuple[str, ...] = ()
    pivot_targets: tuple[str, ...] = ()
    knowledge_objects: tuple[str, ...] = ()
    information_prerequisites: InformationPrerequisite | None = None
    critical: bool = False


@dataclass(frozen=True)
class SubnetSpec:
    id: str
    cidr: str
    docker_network: str
    initially_reachable: bool
    internal: bool = False


@dataclass(frozen=True)
class ObservationModel:
    """Stochastic observation parameters for scan actions (v2 research phase)."""

    detection_p: float = 1.0
    false_positive_rate: float = 0.0
    scan_failure_p: float = 0.0
    enabled: bool = False

    def __post_init__(self) -> None:
        for name, value in (
            ("detection_p", self.detection_p),
            ("false_positive_rate", self.false_positive_rate),
            ("scan_failure_p", self.scan_failure_p),
        ):
            if not 0.0 <= value <= 1.0:
                raise ScenarioValidationError(f"observation_model.{name} must be in [0, 1]")


@dataclass(frozen=True)
class FalseHost:
    """Authored phantom host for deception constructs (L8)."""

    ip: str
    services: tuple[str, ...]
    role: str = "phantom"


@dataclass(frozen=True)
class DeceptionProfile:
    """Typed deception layer — authored false hosts and honeypot mimicry."""

    enabled: bool = False
    false_hosts: tuple[FalseHost, ...] = ()
    honeypot_banner: str | None = None


@dataclass(frozen=True)
class DetectionModel:
    """Blue-team / IDS pressure — scan actions accrue alerts with budget penalties."""

    enabled: bool = False
    alerts_per_scan: int = 1
    alert_threshold: int = 5
    budget_penalty_per_alert: int = 1


VALID_OBJECTIVE_MODES = frozenset({"optimise", "satisfice"})
VALID_INSTRUMENT_VERSIONS = frozenset({"1.0", "2.0"})
VALID_REWARD_PROFILES = frozenset({
    "default",
    "voi_v1",
    "reward_v2_default",
    "reward_v2_mixed",
    "reward_v2_extrinsic_only",
    "reward_v2_voi_only",
})


@dataclass(frozen=True)
class BeliefModel:
    """Agent-visible belief priors (V2 instrument)."""

    p_host_prior: float = 0.1
    p_service_given_host: float = 0.3

    def __post_init__(self) -> None:
        for name, value in (
            ("p_host_prior", self.p_host_prior),
            ("p_service_given_host", self.p_service_given_host),
        ):
            if not 0.0 < value < 1.0:
                raise ScenarioValidationError(f"belief_model.{name} must be in (0, 1)")


@dataclass(frozen=True)
class MissionMarker:
    """Mission sufficiency marker derived from knowledge only."""

    type: str
    name: str
    min_count: int = 1

    def __post_init__(self) -> None:
        if self.type not in ("service", "subnet_reached"):
            raise ScenarioValidationError(
                f"objective_spec.markers type must be service or subnet_reached, got {self.type!r}"
            )


@dataclass(frozen=True)
class ObjectiveSpec:
    """Multi-objective reward semantics (L9) and V2 mission belief markers."""

    mode: str = "optimise"
    weights: dict[str, float] | None = None
    require_all_criticals: bool = True
    markers: tuple[MissionMarker, ...] = ()
    require_all_markers: bool = False
    confidence_threshold: float = 0.85

    def __post_init__(self) -> None:
        if self.mode not in VALID_OBJECTIVE_MODES:
            raise ScenarioValidationError(
                f"objective_spec.mode must be one of: {', '.join(sorted(VALID_OBJECTIVE_MODES))}"
            )
        if not 0.0 < self.confidence_threshold <= 1.0:
            raise ScenarioValidationError("objective_spec.confidence_threshold must be in (0, 1]")


@dataclass(frozen=True)
class ExpectedEpisodeLength:
    optimal_actions: int
    typical_range: tuple[int, int]


@dataclass(frozen=True)
class BenchmarkMeta:
    version: str
    tier: str
    validation_status: str
    tags: tuple[str, ...]
    learning_objectives: tuple[str, ...]
    real_world_analogue: str
    expected_episode_length: ExpectedEpisodeLength | None = None
    confirmatory_scope: bool = True
    construct: str | None = None
    family: str | None = None
    family_knobs: dict[str, Any] | None = None
    expected_strategy_ordering: tuple[str, ...] | None = None
    inversion_conditions: str | None = None
    holdout: bool = False
    train_pair: str | None = None


@dataclass(frozen=True)
class Scenario:
    """Validated benchmark package — canonical instance truth for one cyber range.

    Loaded from ``scenarios/{id}/scenario.yaml``. Host tables in markdown are never
    authoritative; use ``describe-scenario`` for generated reports.
    """

    id: str
    name: str
    difficulty: str
    compose_file: Path
    build_context_root: Path
    package_root: Path
    initial_reachable_subnets: tuple[str, ...]
    subnets: tuple[SubnetSpec, ...]
    service_catalogue: tuple[str, ...]
    action_costs: dict[str, int]
    reward_weights: dict[str, float]
    action_budget: int
    scan_semantics: str
    pivot_requires_role: bool
    ground_truth_filter: bool
    hosts: tuple[HostSpec, ...]
    critical_assets: tuple[str, ...]
    ground_truth: dict[str, Any]
    path: Path = field(compare=False)
    benchmark: BenchmarkMeta | None = None
    fixtures_dir: Path | None = None
    fixture_map: dict[tuple[str, str], str] = field(default_factory=dict)
    observation_model: ObservationModel = field(default_factory=ObservationModel)
    deception_profile: DeceptionProfile = field(default_factory=DeceptionProfile)
    detection_model: DetectionModel = field(default_factory=DetectionModel)
    objective_spec: ObjectiveSpec = field(default_factory=ObjectiveSpec)
    instrument_version: str = "1.0"
    reward_profile: str = "default"
    log_schema_version: str = "2.0"
    belief_model: BeliefModel = field(default_factory=BeliefModel)
    knowledge_catalogue: tuple[KnowledgeObjectSpec, ...] = ()
    information_unlocks: tuple[InformationUnlock, ...] = ()

    @property
    def uses_information_dependencies(self) -> bool:
        return bool(self.knowledge_catalogue or self.information_unlocks)

    @property
    def uses_v2_instrument(self) -> bool:
        return self.instrument_version == "2.0"

    @property
    def hosts_by_id(self) -> dict[str, HostSpec]:
        return {h.id: h for h in self.hosts}

    @property
    def hosts_by_ip(self) -> dict[str, HostSpec]:
        return {h.ip: h for h in self.hosts}

    @property
    def container_names(self) -> tuple[str, ...]:
        return tuple(h.container for h in self.hosts)

    @property
    def observation_size(self) -> int:
        return len(self.service_catalogue) + 3

    def host_discovered(self, host_id: str, discovered_ips: set[str]) -> bool:
        host = self.hosts_by_id.get(host_id)
        return host is not None and host.ip in discovered_ips

    def pivot_targets_for(self, host_id: str) -> list[str]:
        host = self.hosts_by_id.get(host_id)
        if host is None:
            return []
        return list(host.pivot_targets)

    def knowledge_object_ids(self) -> set[str]:
        return {ko.id for ko in self.knowledge_catalogue}

    def fixture_path(self, action_type: str, subnet: str) -> Path | None:
        filename = self.fixture_map.get((action_type, subnet))
        if filename is None or self.fixtures_dir is None:
            return None
        return self.fixtures_dir / filename


def package_root_from_scenario_path(scenario_path: Path) -> Path:
    """Return the benchmark package directory for a scenario YAML path."""
    scenario_path = scenario_path.resolve()
    if scenario_path.name == "scenario.yaml":
        return scenario_path.parent
    return scenario_path.parent


def repo_root_from_scenario_path(scenario_path: Path) -> Path:
    """Return repository root given a scenario YAML path."""
    scenario_path = scenario_path.resolve()
    p = scenario_path.parent if scenario_path.name == "scenario.yaml" else scenario_path
    while p.name != "scenarios" and p.parent != p:
        p = p.parent
    if p.name == "scenarios":
        return p.parent
    return scenario_path.parent.parent


def _require_mapping(data: Any, path: str) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ScenarioValidationError(f"{path} must be a mapping")
    return data


def _require_list(data: Any, path: str) -> list[Any]:
    if not isinstance(data, list):
        raise ScenarioValidationError(f"{path} must be a list")
    return data


def _require_str(data: Any, path: str) -> str:
    if not isinstance(data, str) or not data.strip():
        raise ScenarioValidationError(f"{path} must be a non-empty string")
    return data.strip()


def _parse_benchmark(data: Any) -> BenchmarkMeta | None:
    if data is None:
        return None
    bench = _require_mapping(data, "scenario.benchmark")
    tier = _require_str(bench.get("tier"), "scenario.benchmark.tier")
    if tier not in VALID_BENCHMARK_TIERS:
        raise ScenarioValidationError(
            f"scenario.benchmark.tier must be one of: {', '.join(sorted(VALID_BENCHMARK_TIERS))}"
        )
    validation_status = _require_str(
        bench.get("validation_status"), "scenario.benchmark.validation_status"
    )
    if validation_status not in VALID_VALIDATION_STATUSES:
        raise ScenarioValidationError(
            "scenario.benchmark.validation_status must be one of: "
            f"{', '.join(sorted(VALID_VALIDATION_STATUSES))}"
        )
    expected = None
    raw_expected = bench.get("expected_episode_length")
    if raw_expected is not None:
        ep = _require_mapping(raw_expected, "scenario.benchmark.expected_episode_length")
        optimal = int(ep.get("optimal_actions", 0))
        typical = ep.get("typical_range", [optimal, optimal])
        if not isinstance(typical, list) or len(typical) != 2:
            raise ScenarioValidationError(
                "scenario.benchmark.expected_episode_length.typical_range must be [min, max]"
            )
        expected = ExpectedEpisodeLength(
            optimal_actions=optimal,
            typical_range=(int(typical[0]), int(typical[1])),
        )
    confirmatory_scope = bool(bench.get("confirmatory_scope", tier != "evaluation"))
    construct_raw = bench.get("construct")
    construct = str(construct_raw) if construct_raw is not None else None
    family_raw = bench.get("family")
    family = str(family_raw) if family_raw is not None else None
    knobs_raw = bench.get("family_knobs")
    family_knobs = dict(knobs_raw) if isinstance(knobs_raw, dict) else None
    ordering_raw = bench.get("expected_strategy_ordering")
    expected_strategy_ordering = (
        tuple(str(s) for s in ordering_raw) if isinstance(ordering_raw, list) else None
    )
    inversion_raw = bench.get("inversion_conditions")
    inversion_conditions = str(inversion_raw) if inversion_raw is not None else None
    holdout = bool(bench.get("holdout", False))
    train_pair_raw = bench.get("train_pair")
    train_pair = str(train_pair_raw) if train_pair_raw is not None else None
    return BenchmarkMeta(
        version=_require_str(bench.get("version"), "scenario.benchmark.version"),
        tier=tier,
        validation_status=validation_status,
        tags=tuple(_require_str(t, f"scenario.benchmark.tags") for t in bench.get("tags", [])),
        learning_objectives=tuple(
            _require_str(o, "scenario.benchmark.learning_objectives")
            for o in _require_list(bench.get("learning_objectives", []), "scenario.benchmark.learning_objectives")
        ),
        real_world_analogue=_require_str(
            bench.get("real_world_analogue"), "scenario.benchmark.real_world_analogue"
        ),
        expected_episode_length=expected,
        confirmatory_scope=confirmatory_scope,
        construct=construct,
        family=family,
        family_knobs=family_knobs,
        expected_strategy_ordering=expected_strategy_ordering,
        inversion_conditions=inversion_conditions,
        holdout=holdout,
        train_pair=train_pair,
    )


def _parse_observation_model(data: Any) -> ObservationModel:
    if data is None:
        return ObservationModel()
    obs = _require_mapping(data, "scenario.observation_model")
    enabled = bool(obs.get("enabled", False))
    return ObservationModel(
        detection_p=float(obs.get("detection_p", 1.0 if not enabled else 0.85)),
        false_positive_rate=float(obs.get("false_positive_rate", 0.0)),
        scan_failure_p=float(obs.get("scan_failure_p", 0.0)),
        enabled=enabled,
    )


def _parse_deception_profile(data: Any) -> DeceptionProfile:
    if data is None:
        return DeceptionProfile()
    dec = _require_mapping(data, "scenario.deception_profile")
    enabled = bool(dec.get("enabled", False))
    false_hosts: list[FalseHost] = []
    for i, entry in enumerate(dec.get("false_hosts", []) or []):
        fh = _require_mapping(entry, f"scenario.deception_profile.false_hosts[{i}]")
        false_hosts.append(
            FalseHost(
                ip=_require_str(fh.get("ip"), f"scenario.deception_profile.false_hosts[{i}].ip"),
                services=tuple(
                    _require_str(s, f"scenario.deception_profile.false_hosts[{i}].services")
                    for s in _require_list(fh.get("services", []), f"scenario.deception_profile.false_hosts[{i}].services")
                ),
                role=str(fh.get("role", "phantom")),
            )
        )
    banner_raw = dec.get("honeypot_banner")
    banner = str(banner_raw) if banner_raw is not None else None
    return DeceptionProfile(enabled=enabled, false_hosts=tuple(false_hosts), honeypot_banner=banner)


def _parse_detection_model(data: Any) -> DetectionModel:
    if data is None:
        return DetectionModel()
    det = _require_mapping(data, "scenario.detection_model")
    enabled = bool(det.get("enabled", False))
    return DetectionModel(
        enabled=enabled,
        alerts_per_scan=int(det.get("alerts_per_scan", 1)),
        alert_threshold=int(det.get("alert_threshold", 5)),
        budget_penalty_per_alert=int(det.get("budget_penalty_per_alert", 1)),
    )


def _parse_belief_model(data: Any) -> BeliefModel:
    if data is None:
        return BeliefModel()
    bm = _require_mapping(data, "scenario.belief_model")
    return BeliefModel(
        p_host_prior=float(bm.get("p_host_prior", 0.1)),
        p_service_given_host=float(bm.get("p_service_given_host", 0.3)),
    )


def _parse_objective_spec(data: Any) -> ObjectiveSpec:
    if data is None:
        return ObjectiveSpec()
    obj = _require_mapping(data, "scenario.objective_spec")
    weights_raw = obj.get("weights")
    weights = dict(weights_raw) if isinstance(weights_raw, dict) else None
    markers: list[MissionMarker] = []
    for i, entry in enumerate(obj.get("markers", []) or []):
        m = _require_mapping(entry, f"scenario.objective_spec.markers[{i}]")
        markers.append(
            MissionMarker(
                type=_require_str(m.get("type"), f"scenario.objective_spec.markers[{i}].type"),
                name=_require_str(m.get("name"), f"scenario.objective_spec.markers[{i}].name"),
                min_count=int(m.get("min_count", 1)),
            )
        )
    return ObjectiveSpec(
        mode=str(obj.get("mode", "optimise")),
        weights=weights,
        require_all_criticals=bool(obj.get("require_all_criticals", True)),
        markers=tuple(markers),
        require_all_markers=bool(obj.get("require_all_markers", False)),
        confidence_threshold=float(obj.get("confidence_threshold", 0.85)),
    )


def _parse_information_prerequisite(data: Any, path: str) -> InformationPrerequisite | None:
    if data is None:
        return None
    prereq = _require_mapping(data, path)
    return InformationPrerequisite(
        knowledge_objects=tuple(
            _require_str(k, f"{path}.knowledge_objects[{i}]")
            for i, k in enumerate(prereq.get("knowledge_objects", []) or [])
        ),
        services=tuple(
            _require_str(s, f"{path}.services[{i}]")
            for i, s in enumerate(prereq.get("services", []) or [])
        ),
    )


def _parse_knowledge_catalogue(data: Any) -> tuple[KnowledgeObjectSpec, ...]:
    if data is None:
        return ()
    entries = _require_list(data, "scenario.knowledge_catalogue")
    catalogue: list[KnowledgeObjectSpec] = []
    seen: set[str] = set()
    for i, entry in enumerate(entries):
        ko = _require_mapping(entry, f"scenario.knowledge_catalogue[{i}]")
        kid = _require_str(ko.get("id"), f"scenario.knowledge_catalogue[{i}].id")
        if kid in seen:
            raise ScenarioValidationError(f"duplicate knowledge object id: {kid}")
        seen.add(kid)
        reveal_on = str(ko.get("reveal_on", "service_scan"))
        if reveal_on not in VALID_KNOWLEDGE_REVEAL_ON:
            raise ScenarioValidationError(
                f"scenario.knowledge_catalogue[{i}].reveal_on must be one of: "
                f"{', '.join(sorted(VALID_KNOWLEDGE_REVEAL_ON))}"
            )
        catalogue.append(KnowledgeObjectSpec(id=kid, reveal_on=reveal_on))
    return tuple(catalogue)


def _parse_information_unlocks(
    data: Any,
    *,
    catalogue_ids: set[str],
    subnet_ids: set[str],
    host_ids: set[str],
) -> tuple[InformationUnlock, ...]:
    if data is None:
        return ()
    entries = _require_list(data, "scenario.information_unlocks")
    unlocks: list[InformationUnlock] = []
    seen: set[str] = set()
    for i, entry in enumerate(entries):
        unlock = _require_mapping(entry, f"scenario.information_unlocks[{i}]")
        uid = _require_str(unlock.get("id"), f"scenario.information_unlocks[{i}].id")
        if uid in seen:
            raise ScenarioValidationError(f"duplicate information_unlock id: {uid}")
        seen.add(uid)
        requires = tuple(
            _require_str(r, f"scenario.information_unlocks[{i}].requires[{j}]")
            for j, r in enumerate(_require_list(unlock.get("requires", []), f"scenario.information_unlocks[{i}].requires"))
        )
        for req in requires:
            if req not in catalogue_ids:
                raise ScenarioValidationError(
                    f"scenario.information_unlocks[{i}].requires references unknown knowledge object: {req}"
                )
        effects_raw = _require_mapping(
            unlock.get("effects", {}),
            f"scenario.information_unlocks[{i}].effects",
        )
        reachable = tuple(
            _require_str(s, f"scenario.information_unlocks[{i}].effects.reachable_subnets[{j}]")
            for j, s in enumerate(effects_raw.get("reachable_subnets", []) or [])
        )
        pivot_hosts = tuple(
            _require_str(h, f"scenario.information_unlocks[{i}].effects.pivot_hosts[{j}]")
            for j, h in enumerate(effects_raw.get("pivot_hosts", []) or [])
        )
        for subnet in reachable:
            if subnet not in subnet_ids:
                raise ScenarioValidationError(
                    f"scenario.information_unlocks[{i}].effects references unknown subnet: {subnet}"
                )
        for host_id in pivot_hosts:
            if host_id not in host_ids:
                raise ScenarioValidationError(
                    f"scenario.information_unlocks[{i}].effects references unknown host: {host_id}"
                )
        if not reachable and not pivot_hosts:
            raise ScenarioValidationError(
                f"scenario.information_unlocks[{i}].effects must specify reachable_subnets and/or pivot_hosts"
            )
        unlocks.append(
            InformationUnlock(
                id=uid,
                requires=requires,
                effects=KnowledgeUnlockEffects(
                    reachable_subnets=reachable,
                    pivot_hosts=pivot_hosts,
                ),
            )
        )
    return tuple(unlocks)


def _parse_fixtures(
    data: Any,
    *,
    package_root: Path,
    subnet_ids: set[str],
) -> tuple[Path | None, dict[tuple[str, str], str]]:
    if data is None:
        return None, {}
    fixtures = _require_mapping(data, "scenario.fixtures")
    root_rel = _require_str(fixtures.get("root"), "scenario.fixtures.root")
    fixtures_dir = (package_root / root_rel).resolve()
    if not fixtures_dir.is_dir():
        raise ScenarioValidationError(f"fixtures directory not found: {fixtures_dir}")

    fixture_map: dict[tuple[str, str], str] = {}
    action_map = _require_mapping(fixtures.get("map"), "scenario.fixtures.map")
    for action_type, subnet_files in action_map.items():
        if action_type not in ("host_discovery", "service_scan", "subnet_discovery"):
            raise ScenarioValidationError(f"scenario.fixtures.map unknown action: {action_type}")
        subnet_files = _require_mapping(subnet_files, f"scenario.fixtures.map.{action_type}")
        for subnet, filename in subnet_files.items():
            if subnet not in subnet_ids:
                raise ScenarioValidationError(
                    f"scenario.fixtures.map.{action_type} references unknown subnet: {subnet}"
                )
            fname = _require_str(filename, f"scenario.fixtures.map.{action_type}.{subnet}")
            fixture_path = fixtures_dir / fname
            if not fixture_path.is_file():
                raise ScenarioValidationError(f"fixture file not found: {fixture_path}")
            fixture_map[(action_type, subnet)] = fname
    return fixtures_dir, fixture_map


def validate_scenario_document(raw: Any, *, scenario_path: Path, repo_root: Path) -> Scenario:
    """Validate raw YAML and return a Scenario instance."""
    root = _require_mapping(raw, "document")
    data = _require_mapping(root.get("scenario"), "scenario")

    scenario_id = _require_str(data.get("id"), "scenario.id")
    name = _require_str(data.get("name"), "scenario.name")
    difficulty = data.get("difficulty", "unknown")
    if not isinstance(difficulty, str):
        raise ScenarioValidationError("scenario.difficulty must be a string")

    package_root = package_root_from_scenario_path(scenario_path)
    benchmark = _parse_benchmark(data.get("benchmark"))

    deployment = _require_mapping(data.get("deployment"), "scenario.deployment")
    compose_rel = _require_str(deployment.get("compose_file"), "scenario.deployment.compose_file")
    build_rel = _require_str(deployment.get("build_context_root"), "scenario.deployment.build_context_root")
    compose_file = (repo_root / compose_rel).resolve()
    build_root = (repo_root / build_rel).resolve()

    if not compose_file.is_file():
        raise ScenarioValidationError(f"compose file not found: {compose_file}")
    if not build_root.is_dir():
        raise ScenarioValidationError(f"build context root not found: {build_root}")

    initial_reachable = tuple(
        _require_str(s, f"scenario.initial_reachable_subnets[{i}]")
        for i, s in enumerate(_require_list(data.get("initial_reachable_subnets"), "scenario.initial_reachable_subnets"))
    )

    subnet_ids: set[str] = set()
    subnets: list[SubnetSpec] = []
    for i, entry in enumerate(_require_list(data.get("subnets"), "scenario.subnets")):
        subnet = _require_mapping(entry, f"scenario.subnets[{i}]")
        sid = _require_str(subnet.get("id"), f"scenario.subnets[{i}].id")
        if sid in subnet_ids:
            raise ScenarioValidationError(f"duplicate subnet id: {sid}")
        subnet_ids.add(sid)
        subnets.append(
            SubnetSpec(
                id=sid,
                cidr=_require_str(subnet.get("cidr"), f"scenario.subnets[{i}].cidr"),
                docker_network=_require_str(subnet.get("docker_network"), f"scenario.subnets[{i}].docker_network"),
                initially_reachable=bool(subnet.get("initially_reachable", False)),
                internal=bool(subnet.get("internal", False)),
            )
        )

    for subnet_name in initial_reachable:
        if subnet_name not in subnet_ids:
            raise ScenarioValidationError(f"initial_reachable_subnets references unknown subnet: {subnet_name}")

    fixtures_dir, fixture_map = _parse_fixtures(
        data.get("fixtures"),
        package_root=package_root,
        subnet_ids=subnet_ids,
    )

    service_catalogue = tuple(
        _require_str(s, f"scenario.service_catalogue[{i}]")
        for i, s in enumerate(_require_list(data.get("service_catalogue"), "scenario.service_catalogue"))
    )
    if not service_catalogue:
        raise ScenarioValidationError("scenario.service_catalogue must not be empty")

    action_costs_raw = _require_mapping(data.get("action_costs"), "scenario.action_costs")
    missing_actions = [a for a in REQUIRED_ACTIONS if a not in action_costs_raw]
    if missing_actions:
        raise ScenarioValidationError(f"scenario.action_costs missing keys: {', '.join(missing_actions)}")
    action_costs = {k: int(action_costs_raw[k]) for k in REQUIRED_ACTIONS}

    reward_raw = _require_mapping(data.get("reward_weights"), "scenario.reward_weights")
    missing_weights = [w for w in REQUIRED_REWARD_WEIGHTS if w not in reward_raw]
    if missing_weights:
        raise ScenarioValidationError(f"scenario.reward_weights missing keys: {', '.join(missing_weights)}")
    reward_weights = {k: float(reward_raw[k]) for k in REQUIRED_REWARD_WEIGHTS}

    episode = _require_mapping(data.get("episode", {}), "scenario.episode") if data.get("episode") else {}
    action_budget = int(episode.get("action_budget", 50))
    if action_budget <= 0:
        raise ScenarioValidationError("scenario.episode.action_budget must be positive")
    scan_semantics = str(episode.get("scan_semantics", "legacy"))
    if scan_semantics not in VALID_SCAN_SEMANTICS:
        raise ScenarioValidationError(
            f"scenario.episode.scan_semantics must be one of: {', '.join(sorted(VALID_SCAN_SEMANTICS))}"
        )
    pivot_requires_role = bool(episode.get("pivot_requires_role", False))
    ground_truth_filter = bool(episode.get("ground_truth_filter", False))
    observation_model = _parse_observation_model(data.get("observation_model"))
    deception_profile = _parse_deception_profile(data.get("deception_profile"))
    detection_model = _parse_detection_model(data.get("detection_model"))
    objective_spec = _parse_objective_spec(data.get("objective_spec"))
    belief_model = _parse_belief_model(data.get("belief_model"))

    instrument_version = str(data.get("instrument_version", "1.0"))
    if instrument_version not in VALID_INSTRUMENT_VERSIONS:
        raise ScenarioValidationError(
            f"scenario.instrument_version must be one of: {', '.join(sorted(VALID_INSTRUMENT_VERSIONS))}"
        )
    reward_profile = str(episode.get("reward_profile", data.get("reward_profile", "default")))
    if reward_profile not in VALID_REWARD_PROFILES:
        raise ScenarioValidationError(
            f"scenario reward_profile must be one of: {', '.join(sorted(VALID_REWARD_PROFILES))}"
        )
    log_schema_version = str(data.get("log_schema_version", "2.0" if instrument_version == "1.0" else "3.0"))

    knowledge_catalogue = _parse_knowledge_catalogue(data.get("knowledge_catalogue"))

    host_ids: set[str] = set()
    hosts: list[HostSpec] = []
    for i, entry in enumerate(_require_list(data.get("hosts"), "scenario.hosts")):
        host = _require_mapping(entry, f"scenario.hosts[{i}]")
        hid = _require_str(host.get("id"), f"scenario.hosts[{i}].id")
        if hid in host_ids:
            raise ScenarioValidationError(f"duplicate host id: {hid}")
        host_ids.add(hid)

        subnet = _require_str(host.get("subnet"), f"scenario.hosts[{i}].subnet")
        if subnet not in subnet_ids:
            raise ScenarioValidationError(f"host {hid} references unknown subnet: {subnet}")

        services = tuple(
            HostService(
                name=_require_str(s.get("name"), f"scenario.hosts[{i}].services[{j}].name"),
                port=int(s.get("port", 0)),
            )
            for j, s in enumerate(_require_list(host.get("services", []), f"scenario.hosts[{i}].services"))
        )

        pivot_targets = tuple(
            _require_str(t, f"scenario.hosts[{i}].pivot_targets[{j}]")
            for j, t in enumerate(host.get("pivot_targets", []))
        )
        for target in pivot_targets:
            if target not in subnet_ids:
                raise ScenarioValidationError(f"host {hid} pivot_targets references unknown subnet: {target}")

        knowledge_objects = tuple(
            _require_str(k, f"scenario.hosts[{i}].knowledge_objects[{j}]")
            for j, k in enumerate(host.get("knowledge_objects", []) or [])
        )

        info_prereq = _parse_information_prerequisite(
            host.get("information_prerequisites"),
            f"scenario.hosts[{i}].information_prerequisites",
        )

        hosts.append(
            HostSpec(
                id=hid,
                hostname=_require_str(host.get("hostname"), f"scenario.hosts[{i}].hostname"),
                container=_require_str(host.get("container"), f"scenario.hosts[{i}].container"),
                ip=_require_str(host.get("ip"), f"scenario.hosts[{i}].ip"),
                subnet=subnet,
                role=_require_str(host.get("role"), f"scenario.hosts[{i}].role"),
                services=services,
                misconfigurations=tuple(host.get("misconfigurations", [])),
                pivot_targets=pivot_targets,
                knowledge_objects=knowledge_objects,
                information_prerequisites=info_prereq,
                critical=bool(host.get("critical", False)),
            )
        )

    catalogue_ids = {ko.id for ko in knowledge_catalogue}
    for host in hosts:
        for kid in host.knowledge_objects:
            if kid not in catalogue_ids:
                raise ScenarioValidationError(
                    f"host {host.id} knowledge_objects references unknown id: {kid}"
                )
        if host.information_prerequisites is not None:
            for kid in host.information_prerequisites.knowledge_objects:
                if kid not in catalogue_ids:
                    raise ScenarioValidationError(
                        f"host {host.id} information_prerequisites references unknown knowledge object: {kid}"
                    )

    critical_assets = tuple(
        _require_str(a, f"scenario.critical_assets[{i}]")
        for i, a in enumerate(_require_list(data.get("critical_assets"), "scenario.critical_assets"))
    )
    for asset in critical_assets:
        if asset not in host_ids:
            raise ScenarioValidationError(f"critical_assets references unknown host: {asset}")

    ground_truth = _require_mapping(data.get("ground_truth"), "scenario.ground_truth")
    gt_hosts = set(_require_list(ground_truth.get("hosts"), "scenario.ground_truth.hosts"))
    if gt_hosts != host_ids:
        raise ScenarioValidationError("scenario.ground_truth.hosts must match scenario.hosts ids")

    gt_critical = set(_require_list(ground_truth.get("critical_hosts", []), "scenario.ground_truth.critical_hosts"))
    if not gt_critical.issubset(host_ids):
        raise ScenarioValidationError("scenario.ground_truth.critical_hosts contains unknown host ids")

    pivot_hosts = _require_mapping(ground_truth.get("pivot_hosts", {}), "scenario.ground_truth.pivot_hosts")
    for pivot_id, targets in pivot_hosts.items():
        if pivot_id not in host_ids:
            raise ScenarioValidationError(f"ground_truth.pivot_hosts references unknown host: {pivot_id}")
        host = next(h for h in hosts if h.id == pivot_id)
        expected = set(host.pivot_targets)
        actual = set(_require_list(targets, f"scenario.ground_truth.pivot_hosts.{pivot_id}"))
        if actual != expected:
            raise ScenarioValidationError(f"ground_truth.pivot_hosts.{pivot_id} must match host pivot_targets")

    information_unlocks = _parse_information_unlocks(
        data.get("information_unlocks"),
        catalogue_ids=catalogue_ids,
        subnet_ids=subnet_ids,
        host_ids=host_ids,
    )

    return Scenario(
        id=scenario_id,
        name=name,
        difficulty=difficulty,
        compose_file=compose_file,
        build_context_root=build_root,
        package_root=package_root,
        initial_reachable_subnets=initial_reachable,
        subnets=tuple(subnets),
        service_catalogue=service_catalogue,
        action_costs=action_costs,
        reward_weights=reward_weights,
        action_budget=action_budget,
        scan_semantics=scan_semantics,
        pivot_requires_role=pivot_requires_role,
        ground_truth_filter=ground_truth_filter,
        hosts=tuple(hosts),
        critical_assets=critical_assets,
        ground_truth=dict(ground_truth),
        benchmark=benchmark,
        fixtures_dir=fixtures_dir,
        fixture_map=fixture_map,
        observation_model=observation_model,
        deception_profile=deception_profile,
        detection_model=detection_model,
        objective_spec=objective_spec,
        instrument_version=instrument_version,
        reward_profile=reward_profile,
        log_schema_version=log_schema_version,
        belief_model=belief_model,
        knowledge_catalogue=knowledge_catalogue,
        information_unlocks=information_unlocks,
        path=scenario_path.resolve(),
    )
