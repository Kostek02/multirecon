"""Procedural scenario generator for V2 generalisation benchmarks."""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class GeneratorParams:
    n_hosts: int = 8
    n_subnets: int = 3
    pivot_depth: int = 2
    critical_count: int = 1
    distractor_ratio: float = 0.3
    seed: int = 42


def sample_params(rng: random.Random, *, family: str = "generalisation_train") -> GeneratorParams:
    """Sample topology parameters for procedural instances."""
    if family == "holdout_chain_v2":
        return GeneratorParams(n_hosts=20, n_subnets=5, pivot_depth=4, seed=rng.randint(1, 10_000))
    if family == "holdout_labyrinth_v2":
        return GeneratorParams(n_hosts=15, n_subnets=4, pivot_depth=3, seed=rng.randint(1, 10_000))
    if family == "holdout_sinkhole_v2":
        return GeneratorParams(n_hosts=17, n_subnets=3, pivot_depth=3, seed=rng.randint(1, 10_000))
    return GeneratorParams(
        n_hosts=rng.randint(6, 12),
        n_subnets=rng.randint(2, 4),
        pivot_depth=rng.randint(1, 3),
        seed=rng.randint(1, 10_000),
    )


def build_scenario_document(
    scenario_id: str,
    params: GeneratorParams,
    *,
    instrument_version: str = "2.0",
) -> dict[str, Any]:
    """Build minimal scenario YAML document (skeleton for fixture synthesis)."""
    subnets = [
        {"id": "dmz", "cidr": "10.30.1.0/24", "docker_network": "gen_dmz", "initially_reachable": True},
    ]
    for i in range(1, params.n_subnets):
        subnets.append(
            {
                "id": f"internal_{i}",
                "cidr": f"10.30.{i + 1}.0/24",
                "docker_network": f"gen_internal_{i}",
                "initially_reachable": False,
                "internal": True,
            }
        )
    hosts = []
    for h in range(params.n_hosts):
        subnet = "dmz" if h == 0 else f"internal_{min(h % max(params.n_subnets - 1, 1), params.n_subnets - 1)}"
        hosts.append(
            {
                "id": f"host{h:02d}",
                "hostname": f"host{h:02d}",
                "container": f"gen_host{h:02d}",
                "ip": f"10.30.{1 + (h % params.n_subnets)}.{h + 10}",
                "subnet": subnet,
                "role": "pivot" if h == 0 else "standard",
                "services": [{"name": "ssh", "port": 22}],
                "critical": h == params.n_hosts - 1,
                "pivot_targets": [f"internal_1"] if h == 0 and params.n_subnets > 1 else [],
            }
        )
    return {
        "scenario": {
            "id": scenario_id,
            "name": scenario_id,
            "difficulty": "generated",
            "instrument_version": instrument_version,
            "log_schema_version": "3.0",
            "reward_profile": "reward_v2_mixed",
            "initial_reachable_subnets": ["dmz"],
            "subnets": subnets,
            "service_catalogue": ["ssh", "http", "mysql"],
            "action_costs": {
                "host_discovery": 1,
                "service_scan": 3,
                "subnet_discovery": 2,
                "pivot": 2,
                "stop": 0,
            },
            "reward_weights": {
                "new_host": 10.0,
                "new_service": 5.0,
                "new_subnet": 15.0,
                "pivot_unlock": 20.0,
                "redundancy_penalty": -2.0,
            },
            "episode": {
                "action_budget": 40,
                "scan_semantics": "distinct",
                "pivot_requires_role": True,
                "reward_profile": "reward_v2_mixed",
            },
            "belief_model": {"p_host_prior": 0.1, "p_service_given_host": 0.3},
            "objective_spec": {
                "mode": "satisfice",
                "markers": [{"type": "service", "name": "mysql"}],
                "require_all_markers": False,
                "confidence_threshold": 0.85,
            },
            "observation_model": {
                "enabled": True,
                "detection_p": 0.85,
                "false_positive_rate": 0.05,
                "scan_failure_p": 0.02,
            },
            "hosts": hosts,
            "critical_assets": [hosts[-1]["id"]],
            "ground_truth": {
                "hosts": [h["id"] for h in hosts],
                "critical_hosts": [h["id"] for h in hosts if h.get("critical")],
                "pivot_hosts": {hosts[0]["id"]: hosts[0].get("pivot_targets", [])},
                "services": {},
                "scan_ranges": {"dmz": "10.30.1.0/24"},
            },
            "generator": {
                "family": "procedural",
                "seed": params.seed,
                "params": {
                    "n_hosts": params.n_hosts,
                    "n_subnets": params.n_subnets,
                    "pivot_depth": params.pivot_depth,
                },
            },
        }
    }
