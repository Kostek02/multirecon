"""Bounded oracle solver — shortest budget-feasible path to critical coverage.

Replaces hand-authored paths for new scenarios when tag-specific derivation is absent.
Uses deterministic offline fixture backend for planning.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

from envs.action import Action, ActionType, valid_actions
from envs.multirecon_env import MultiReconEnv
from envs.state import EnvState
from mrf.benchmark.oracle_derive import OracleStep, derive_oracle_path
from mrf.config import Scenario
from mrf.executor.scan_backend import OfflineFixtureBackend
from mrf.logging.coverage import compute_coverage


@dataclass(frozen=True)
class OracleSolution:
    actions: tuple[Action, ...]
    total_cost: int
    critical_coverage: float
    verified: bool
    search_nodes: int


def _state_fingerprint(state: EnvState) -> str:
    knowledge = state.knowledge
    payload = {
        "hosts": sorted(knowledge.discovered_hosts.keys()),
        "services": {
            ip: sorted(services) for ip, services in sorted(knowledge.discovered_services.items())
        },
        "reachable": sorted(state.reachability.reachable_subnets if state.reachability else []),
        "budget": state.budget_remaining,
        "steps": state.steps,
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def _planning_env(scenario: Scenario) -> MultiReconEnv:
    # Force OfflineFixtureBackend: observation_model.enabled would otherwise
    # upgrade offline_fixture → unseeded stochastic_fixture and break verify.
    return MultiReconEnv(
        scenario_id=scenario.id,
        scenario=scenario,
        log_runs=False,
        backend_mode="offline_fixture",
        scan_backend=OfflineFixtureBackend(),
    )


def _replay_to_state(
    scenario: Scenario,
    path: tuple[Action, ...],
) -> EnvState:
    env = _planning_env(scenario)
    try:
        env.reset()
        for action in path:
            env.step(action)
        return env.state
    finally:
        env.close()


def _step_from_path(
    scenario: Scenario,
    path: tuple[Action, ...],
    action: Action,
) -> tuple[EnvState, bool]:
    env = _planning_env(scenario)
    try:
        env.reset()
        for prior in path:
            env.step(prior)
        result = env.step(action)
        return env.state, bool(result.terminated or result.truncated)
    finally:
        env.close()


def solve_oracle_path(
    scenario: Scenario,
    *,
    max_depth: int = 40,
    max_nodes: int = 50_000,
) -> OracleSolution:
    """Breadth-first search for minimum-cost path reaching critical coverage ≥ 1.0."""
    start_state = _replay_to_state(scenario, ())
    start_cov = compute_coverage(start_state.knowledge, start_state.reachability, scenario)
    if start_cov.get("critical", 0.0) >= 1.0:
        return OracleSolution(actions=(), total_cost=0, critical_coverage=1.0, verified=True, search_nodes=1)

    queue: list[tuple[tuple[Action, ...], int]] = [((), 0)]
    visited: set[str] = {_state_fingerprint(start_state)}
    nodes = 0
    best: OracleSolution | None = None

    while queue and nodes < max_nodes:
        path, cost = queue.pop(0)
        state = _replay_to_state(scenario, path)
        nodes += 1
        if len(path) >= max_depth:
            continue

        for action in valid_actions(state, scenario):
            step_cost = action.cost(scenario)
            new_cost = cost + step_cost
            if new_cost > scenario.action_budget:
                continue
            next_state, terminated = _step_from_path(scenario, path, action)
            fp = _state_fingerprint(next_state)
            if fp in visited:
                continue
            visited.add(fp)
            new_path = path + (action,)
            cov = compute_coverage(next_state.knowledge, next_state.reachability, scenario)
            critical = float(cov.get("critical", 0.0))
            if critical >= 1.0:
                candidate = OracleSolution(
                    actions=new_path,
                    total_cost=new_cost,
                    critical_coverage=critical,
                    verified=True,
                    search_nodes=nodes,
                )
                if best is None or new_cost < best.total_cost:
                    best = candidate
                continue
            if terminated:
                continue
            queue.append((new_path, new_cost))

    if best is not None:
        return best

    fallback = derive_oracle_path(scenario)
    fallback_cost = sum(s.cost for s in fallback)
    return OracleSolution(
        actions=tuple(
            Action(
                type=ActionType(s.action),
                target_subnet=s.target_subnet,
                target_host=s.target_host,
            )
            for s in fallback
        ),
        total_cost=fallback_cost,
        critical_coverage=0.0,
        verified=False,
        search_nodes=nodes,
    )


def oracle_steps_from_solution(scenario: Scenario, solution: OracleSolution) -> list[OracleStep]:
    """Convert solver output to narrative OracleStep records."""
    steps: list[OracleStep] = []
    for action in solution.actions:
        steps.append(
            OracleStep(
                action=action.type.value,
                target_subnet=action.target_subnet,
                target_host=action.target_host,
                cost=action.cost(scenario),
                rationale=f"Solver-selected {action.type.value} (cost {action.cost(scenario)})",
            )
        )
    steps.append(
        OracleStep(
            action="stop",
            cost=0,
            rationale="Solver termination after critical coverage reached",
            stop_justification=f"Verified={solution.verified}; total cost {solution.total_cost}",
        )
    )
    return steps


def verify_oracle_solution(scenario: Scenario, solution: OracleSolution) -> bool:
    """Replay solver path and confirm critical coverage."""
    state = _replay_to_state(scenario, solution.actions)
    cov = compute_coverage(state.knowledge, state.reachability, scenario)
    return float(cov.get("critical", 0.0)) >= 1.0
