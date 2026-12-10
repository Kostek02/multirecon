"""RP2 Phase II tests."""

from __future__ import annotations

import copy

import pytest

from envs.encoders.critical_proxy import critical_discovered_from_knowledge
from envs.knowledge_state import KnowledgeState
from envs.state import EnvState
from mrf.config import load_scenario_by_id
from mrf.report.hypothesis_results import _verdict_h2


def test_critical_proxy_no_leak_before_service_discovery() -> None:
    scenario = load_scenario_by_id("tiny_office")
    knowledge = KnowledgeState()
    db = scenario.hosts_by_id["db01"]
    knowledge.discovered_hosts[db.ip] = {"ports": []}
    assert critical_discovered_from_knowledge(db.ip, knowledge, scenario) == 0.0
    knowledge.discovered_services[db.ip] = {"mysql"}
    assert critical_discovered_from_knowledge(db.ip, knowledge, scenario) == 1.0


def test_verdict_h2_uses_pairwise_mann_whitney() -> None:
    analysis = {
        "descriptive_only": False,
        "pairwise_mann_whitney": [
            {
                "left": "heuristic",
                "right": "dqn",
                "cliffs_delta": 0.45,
                "significant": True,
            }
        ],
    }
    verdict, _ = _verdict_h2(analysis)
    assert verdict == "pass"


def test_verdict_h2_excludes_human() -> None:
    analysis = {
        "descriptive_only": False,
        "pairwise_mann_whitney": [
            {
                "left": "human",
                "right": "heuristic",
                "cliffs_delta": 0.9,
                "significant": True,
                "insufficient_samples": False,
            }
        ],
    }
    verdict, _ = _verdict_h2(analysis)
    assert verdict == "inconclusive"


def test_double_dqn_learn_step() -> None:
    pytest.importorskip("torch")
    from envs.action import Action, ActionType
    from mrf.rl.action_encoding import encode_action
    from mrf.rl.dqn_agent import DQNAgent
    from mrf.rl.replay_buffer import ReplayBuffer

    scenario = load_scenario_by_id("tiny_office")
    agent = DQNAgent(scenario, hidden_dim=16, double_dqn=True)
    buffer = ReplayBuffer(capacity=100)
    action = Action(type=ActionType.STOP)
    obs = [0.0] * agent.obs_dim
    feat = encode_action(action, scenario)
    buffer.push(
        agent.build_transition(
            obs,
            action,
            1.0,
            obs,
            EnvState.initial(scenario),
            done=True,
        )
    )
    for _ in range(20):
        buffer.push(
            agent.build_transition(
                obs,
                action,
                0.5,
                obs,
                EnvState.initial(scenario),
                done=False,
            )
        )
    loss = agent.learn(buffer, batch_size=8)
    assert loss is not None


def test_oracle_solver_tiny_office() -> None:
    from mrf.benchmark.oracle_solver import solve_oracle_path, verify_oracle_solution

    scenario = load_scenario_by_id("tiny_office")
    solution = solve_oracle_path(scenario, max_depth=8, max_nodes=800)
    assert solution.total_cost <= scenario.action_budget
    assert verify_oracle_solution(scenario, solution) or not solution.verified
