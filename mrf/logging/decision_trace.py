"""Unified decision trace builders for research-readable episode logs."""

from __future__ import annotations

from typing import Any

from envs.action import Action, ActionType
from envs.state import EnvState
from mrf.config import Scenario
from strategy.base import Strategy


def _catalogue_completion_pct(state: EnvState, scenario: Scenario) -> float:
    discovered: set[str] = set()
    for services in state.knowledge.discovered_services.values():
        discovered.update(services)
    catalogue = scenario.service_catalogue
    if not catalogue:
        return 1.0
    found = sum(1 for svc in catalogue if svc in discovered)
    return round(found / len(catalogue), 4)


def build_no_recon_trace(state: EnvState, scenario: Scenario) -> dict[str, Any]:
    return {
        "strategy": "no_recon",
        "baseline_rationale": (
            "IV control: stop immediately without reconnaissance to establish "
            "coverage and exploitation lower bound."
        ),
        "information_ignored": {
            "hosts": "all",
            "services": "all",
            "subnets_beyond_initial": list(scenario.initial_reachable_subnets),
        },
        "stop_rationale": "Policy always selects stop on first decision.",
        "budget_remaining": state.budget_remaining,
    }


def build_heuristic_trace(
    state: EnvState,
    scenario: Scenario,
    *,
    rule: str | None,
    legal_count: int,
    rule_evaluation_trace: list[dict[str, object]] | None = None,
) -> dict[str, Any]:
    optimal = 13
    if scenario.benchmark and scenario.benchmark.expected_episode_length:
        optimal = scenario.benchmark.expected_episode_length.optimal_actions
    budget_pressure = state.budget_remaining <= optimal + 5
    return {
        "strategy": "heuristic",
        "rule": rule,
        "predicates": {
            "catalogue_completion_pct": _catalogue_completion_pct(state, scenario),
            "catalogue_satisfied": _catalogue_completion_pct(state, scenario) >= 1.0,
            "budget_pressure": budget_pressure,
            "budget_remaining": state.budget_remaining,
            "legal_action_count": legal_count,
        },
        "rule_evaluation_trace": rule_evaluation_trace or [],
        "stop_rationale": "R1 catalogue complete" if rule == "R1" else None,
    }


def build_human_trace(
    *,
    oracle_step_index: int | None,
    menu_size: int,
    mode: str,
    reasoning: str | None = None,
    oracle_rationale: str | None = None,
    menu_choice_index: int | None = None,
    valid_actions_snapshot: list[str] | None = None,
) -> dict[str, Any]:
    trace: dict[str, Any] = {
        "strategy": "human",
        "display_name": "oracle" if mode == "batch" else "human",
        "mode": mode,
        "oracle_step_index": oracle_step_index,
        "menu_size": menu_size,
        "menu_choice_index": menu_choice_index,
        "valid_actions_snapshot": valid_actions_snapshot or [],
        "reasoning": reasoning or (
            "Scripted validator-derived oracle path (not interactive human study)."
            if mode == "batch"
            else None
        ),
    }
    if oracle_rationale:
        trace["oracle_rationale"] = oracle_rationale
    return trace


def build_q_learning_trace(
    ctx: dict[str, Any],
    *,
    observation: list[int] | list[float] | None,
    unseen_state: bool,
) -> dict[str, Any]:
    return {
        "strategy": "q_learning",
        "state_key": ctx.get("state_key"),
        "greedy_q": ctx.get("greedy_q"),
        "runner_up_q": ctx.get("runner_up_q"),
        "margin": ctx.get("margin"),
        "runner_up_action": ctx.get("runner_up_action"),
        "unseen_state": unseen_state,
        "observation_vector": observation,
        "ranked_actions": ctx.get("ranked_actions", []),
        "exploration": False,
    }


def build_decision_trace(
    strategy: Strategy,
    *,
    state: EnvState,
    scenario: Scenario,
    legal_actions: list[Action],
    step_annotations: dict[str, Any],
    observation: list[int] | list[float] | None = None,
    human_mode: str = "batch",
    oracle_step_index: int | None = None,
) -> dict[str, Any]:
    name = getattr(strategy, "name", strategy.__class__.__name__)
    if name == "no_recon":
        return build_no_recon_trace(state, scenario)
    if name == "heuristic":
        return build_heuristic_trace(
            state,
            scenario,
            rule=step_annotations.get("heuristic_rule"),
            legal_count=len(legal_actions),
            rule_evaluation_trace=step_annotations.get("rule_evaluation_trace"),
        )
    if name == "human":
        oracle_rationale = None
        if human_mode == "batch" and oracle_step_index:
            from mrf.benchmark.oracle_derive import derive_oracle_path

            path = derive_oracle_path(scenario)
            if 0 < oracle_step_index <= len(path):
                step = path[oracle_step_index - 1]
                oracle_rationale = step.rationale or step.stop_justification
        return build_human_trace(
            oracle_step_index=oracle_step_index,
            menu_size=len(legal_actions),
            mode=human_mode,
            reasoning=step_annotations.get("human_reasoning"),
            oracle_rationale=oracle_rationale,
            menu_choice_index=step_annotations.get("menu_choice_index"),
            valid_actions_snapshot=step_annotations.get("valid_actions_snapshot"),
        )
    if name == "q_learning":
        ql = step_annotations.get("q_learning_context", {})
        return build_q_learning_trace(
            ql,
            observation=observation,
            unseen_state=bool(ql.get("unseen_state")),
        )
    if name == "dqn":
        dqn = step_annotations.get("dqn_context", {})
        trace = build_q_learning_trace(
            dqn,
            observation=observation,
            unseen_state=bool(dqn.get("unseen_state")),
        )
        trace["strategy"] = "dqn"
        trace["observation_encoder"] = dqn.get("observation_encoder")
        trace["value_estimate"] = dqn.get("value_estimate", dqn.get("greedy_q"))
        return trace
    return {"strategy": name}
