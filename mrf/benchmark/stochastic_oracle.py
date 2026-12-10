"""Expected-value oracle reference under stochastic observation model (v2)."""

from __future__ import annotations

import random
from dataclasses import dataclass

from mrf.config import Scenario
from mrf.benchmark.oracle_derive import OracleStep, derive_oracle_path


@dataclass
class StochasticOracleReference:
    """Monte-Carlo estimate of oracle performance under observation noise."""

    mean_steps: float
    std_steps: float
    success_rate: float
    n_simulations: int
    deterministic_steps: int


def estimate_stochastic_oracle(
    scenario: Scenario,
    *,
    n_simulations: int = 100,
    seed: int = 42,
) -> StochasticOracleReference:
    """Estimate oracle path length distribution under stochastic scans."""
    obs = getattr(scenario, "observation_model", None)
    det_steps = derive_oracle_path(scenario)
    det_len = len(det_steps)

    if obs is None or not obs.enabled:
        return StochasticOracleReference(
            mean_steps=float(det_len),
            std_steps=0.0,
            success_rate=1.0,
            n_simulations=0,
            deterministic_steps=det_len,
        )

    rng = random.Random(seed)
    simulated_lengths: list[int] = []
    successes = 0
    for _ in range(n_simulations):
        extra_steps = 0
        failed = False
        for step in det_steps:
            if step.action in ("host_discovery", "service_scan", "subnet_discovery"):
                if rng.random() < obs.scan_failure_p:
                    extra_steps += 1
                    failed = True
                    break
                if rng.random() > obs.detection_p:
                    extra_steps += 1
        if not failed:
            successes += 1
        simulated_lengths.append(det_len + extra_steps)

    mean_len = sum(simulated_lengths) / len(simulated_lengths)
    variance = sum((x - mean_len) ** 2 for x in simulated_lengths) / len(simulated_lengths)
    return StochasticOracleReference(
        mean_steps=round(mean_len, 2),
        std_steps=round(variance ** 0.5, 2),
        success_rate=round(successes / n_simulations, 4),
        n_simulations=n_simulations,
        deterministic_steps=det_len,
    )
