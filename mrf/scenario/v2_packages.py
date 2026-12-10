"""V2 scenario package registry — maps v2 IDs to v1 source packages."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class V2PackageSpec:
    """How to build a v2 scenario package from a v1 source."""

    v2_id: str
    source_id: str
    mission_service: str = "mysql"
    family: str = "construct"
    description: str = ""


# Authoritative v2 benchmark suite (quality > quantity).
V2_PACKAGE_REGISTRY: tuple[V2PackageSpec, ...] = (
    V2PackageSpec("tiny_office_v2", "tiny_office", mission_service="mysql", family="calibration"),
    V2PackageSpec("small_office_v2", "small_office", mission_service="mysql", family="training_anchor"),
    V2PackageSpec("stopping_voi_v2", "stopping_voi", mission_service="mysql", family="stopping_voi"),
    V2PackageSpec("budget_pressure_v2", "budget_pressure_v1", mission_service="mysql", family="budget"),
    V2PackageSpec("sparse_observation_v2", "sparse_observation_v1", mission_service="mysql", family="sparse_obs"),
    V2PackageSpec("false_positives_v2", "false_positives_v1", mission_service="mysql", family="deception"),
    V2PackageSpec("pivot_ambiguity_v2", "pivot_ambiguity", mission_service="mysql", family="pivot_ambiguity"),
    V2PackageSpec("deep_chain_v2", "deep_chain_v1", mission_service="mysql", family="deep_chain"),
    V2PackageSpec("apex_labyrinth_v2", "apex_labyrinth_v1", mission_service="mysql", family="apex"),
    V2PackageSpec("sinkhole_alpha_v2", "sinkhole_alpha_v1", mission_service="mysql", family="deception"),
)

V2_INSTRUMENT_DEFAULTS = {
    "instrument_version": "2.0",
    "log_schema_version": "3.0",
    "reward_profile": "reward_v2_mixed",
    "belief_model": {"p_host_prior": 0.1, "p_service_given_host": 0.3},
    "objective_spec": {
        "mode": "satisfice",
        "require_all_markers": False,
        "confidence_threshold": 0.85,
    },
}
