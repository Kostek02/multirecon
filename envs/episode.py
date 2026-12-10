"""One step of the MDP: action -> scan -> parse -> knowledge -> reward -> obs.

Used by MultiReconEnv and the replay tests. Pass scan_backend normally, or
xml_path when you just want to inject a fixture in unit tests.
"""

from __future__ import annotations

import time
from pathlib import Path

from envs.action import Action, ActionType, validate_action
from envs.belief.entropy import belief_entropy, entropy_delta
from envs.belief.update import update_belief_from_scan, update_belief_on_subnet_unlock
from envs.information_dependency import (
    evaluate_information_unlocks,
    reveal_knowledge_on_scan,
)
from envs.knowledge_state import filter_parsed_to_known_hosts
from envs.observation import knowledge_to_observation
from envs.parser import parse_nmap_xml
from envs.reward import RewardBreakdown, compute_reward
from envs.reward_v2 import RewardBreakdownV2, compute_reward_v2
from envs.state import EnvState
from envs.types import StepResult
from envs.voi.engine import marginal_voi_at_stop, score_legal_actions
from mrf.config import Scenario, load_scenario
from mrf.logging.coverage import compute_coverage
from mrf.executor.scan_backend import ScanBackend, ScanResult


def _zero_reward() -> RewardBreakdown:
    return RewardBreakdown(0.0, 0.0, 0.0, 0.0, 0.0)


def _observation(
    state: EnvState,
    scenario: Scenario,
    *,
    observation_encoder: str = "obs_v1",
) -> list[int] | list[float]:
    reachability = state.reachability
    assert reachability is not None
    return knowledge_to_observation(
        state.knowledge,
        scenario,
        reachability,
        encoder_id=observation_encoder,
        env_state=state,
    )


def step(
    action: Action,
    *,
    state: EnvState | None = None,
    scenario: Scenario | None = None,
    scan_backend: ScanBackend | None = None,
    xml_path: str | Path | None = None,
    observation_encoder: str = "obs_v1",
) -> StepResult:
    """Execute one reconnaissance step.

    Pipeline: validate action → scan (if applicable) → parse XML → update knowledge
    and reachability → compute reward → emit observation vector.

    Side effects: mutates ``state`` in place. Does not write logs (``MultiReconEnv`` does).
    """
    scenario = scenario or (state.scenario if state else load_scenario())
    state = state or EnvState.initial(scenario)
    reachability = state.reachability
    assert reachability is not None

    error = validate_action(action, state, scenario)
    if error:
        return StepResult(
            action=action,
            observation=_observation(state, scenario, observation_encoder=observation_encoder),
            reward=0.0,
            reward_breakdown=_zero_reward(),
            terminated=False,
            truncated=False,
            metadata={
                "new_facts": 0,
                "new_hosts": 0,
                "new_services": 0,
                "blocked": True,
                "invalid": True,
                "error": error,
                "subnet": action.target_subnet,
            },
        )

    if action.type is ActionType.STOP:
        state.steps += 1
        reward = compute_reward(
            scenario=scenario,
            action=action,
            new_hosts=0,
            new_services=0,
            subnets_unlocked=0,
            blocked=False,
        )
        return StepResult(
            action=action,
            observation=_observation(state, scenario, observation_encoder=observation_encoder),
            reward=reward.total,
            reward_breakdown=reward,
            terminated=True,
            truncated=False,
            metadata={
                "new_facts": 0,
                "new_hosts": 0,
                "new_services": 0,
                "blocked": False,
                "invalid": False,
                "subnet": None,
            },
        )

    state.budget_remaining -= action.cost(scenario)
    state.steps += 1
    hosts_before = state.knowledge.host_count()
    services_before = state.knowledge.service_count()

    blocked = False
    subnets_unlocked = 0
    new_facts = 0
    scan_xml_path: str | None = None
    scan_result_obj: ScanResult | None = None
    phantom_hosts_filtered = 0
    belief_before = state.belief.copy() if state.belief is not None else None
    scan_failed = False
    parsed_for_belief: list = []

    knowledge_objects_revealed: list[str] = []
    information_unlocks_fired: list[str] = []

    if action.type is ActionType.PIVOT:
        assert action.target_host is not None
        unlocked = reachability.execute_pivot(
            action.target_host, scenario.pivot_targets_for(action.target_host)
        )
        subnets_unlocked = len(unlocked)
        new_facts = subnets_unlocked
        if state.belief is not None and unlocked:
            state.belief = update_belief_on_subnet_unlock(
                state.belief,
                scenario,
                unlocked,
                set(reachability.reachable_subnets),
            )

    elif action.type in (ActionType.HOST_DISCOVERY, ActionType.SERVICE_SCAN, ActionType.SUBNET_DISCOVERY):
        assert action.target_subnet is not None
        if not reachability.can_scan_subnet(action.target_subnet):
            blocked = True
        elif scan_backend is not None:
            scan_started = time.perf_counter()
            scan_result_obj = scan_backend.scan(action, scenario, state)
            scan_duration_ms = int((time.perf_counter() - scan_started) * 1000)
            if scan_result_obj is not None:
                scan_result_obj = ScanResult(
                    xml_path=scan_result_obj.xml_path,
                    parsed_hosts=scan_result_obj.parsed_hosts,
                    raw_xml=scan_result_obj.raw_xml,
                    fixture_id=scan_result_obj.fixture_id,
                    backend_mode=scan_result_obj.backend_mode,
                    scan_execution=scan_result_obj.scan_execution,
                    scan_duration_ms=scan_duration_ms,
                )
                if scan_result_obj.parsed_hosts:
                    parsed = scan_result_obj.parsed_hosts
                    parsed_for_belief = list(parsed)
                    if scenario.ground_truth_filter:
                        parsed, phantom_hosts_filtered = filter_parsed_to_known_hosts(
                            parsed,
                            set(scenario.hosts_by_ip.keys()),
                        )
                        scan_result_obj = ScanResult(
                            xml_path=scan_result_obj.xml_path,
                            parsed_hosts=parsed,
                            raw_xml=scan_result_obj.raw_xml,
                            fixture_id=scan_result_obj.fixture_id,
                            backend_mode=scan_result_obj.backend_mode,
                            scan_execution=scan_result_obj.scan_execution,
                            scan_duration_ms=scan_result_obj.scan_duration_ms,
                        )
                    new_facts = state.knowledge.update_from_parsed(parsed)
                    if action.type is ActionType.SERVICE_SCAN and scenario.uses_information_dependencies:
                        scanned_ips = {e.get("host") for e in parsed if e.get("host")}
                        knowledge_objects_revealed = reveal_knowledge_on_scan(
                            state.knowledge,
                            scenario,
                            scanned_host_ips=scanned_ips,
                        )
                        new_facts += len(knowledge_objects_revealed)
                        subnets_before = set(reachability.reachable_subnets)
                        information_unlocks_fired = evaluate_information_unlocks(
                            state.knowledge,
                            reachability,
                            scenario,
                        )
                        newly_reachable = sorted(reachability.reachable_subnets - subnets_before)
                        if state.belief is not None and newly_reachable:
                            state.belief = update_belief_on_subnet_unlock(
                                state.belief,
                                scenario,
                                newly_reachable,
                                set(reachability.reachable_subnets),
                            )
                        subnets_unlocked += len(newly_reachable)
                    if scan_result_obj.xml_path is not None:
                        scan_xml_path = str(scan_result_obj.xml_path)
        elif xml_path is not None:
            parsed = parse_nmap_xml(xml_path)
            parsed_for_belief = list(parsed)
            if scenario.ground_truth_filter:
                parsed, phantom_hosts_filtered = filter_parsed_to_known_hosts(
                    parsed,
                    set(scenario.hosts_by_ip.keys()),
                )
            new_facts = state.knowledge.update_from_parsed(parsed)
            if action.type is ActionType.SERVICE_SCAN and scenario.uses_information_dependencies:
                scanned_ips = {e.get("host") for e in parsed if e.get("host")}
                knowledge_objects_revealed = reveal_knowledge_on_scan(
                    state.knowledge,
                    scenario,
                    scanned_host_ips=scanned_ips,
                )
                new_facts += len(knowledge_objects_revealed)
                subnets_before = set(reachability.reachable_subnets)
                information_unlocks_fired = evaluate_information_unlocks(
                    state.knowledge,
                    reachability,
                    scenario,
                )
                newly_reachable = sorted(reachability.reachable_subnets - subnets_before)
                if state.belief is not None and newly_reachable:
                    state.belief = update_belief_on_subnet_unlock(
                        state.belief,
                        scenario,
                        newly_reachable,
                        set(reachability.reachable_subnets),
                    )
                subnets_unlocked += len(newly_reachable)
            scan_xml_path = str(xml_path)

    if state.belief is not None and scenario.uses_v2_instrument:
        if parsed_for_belief:
            state.belief = update_belief_from_scan(
                state.belief,
                parsed_for_belief,
                scenario=scenario,
                scan_failed=scan_failed,
            )
        elif reachability is not None:
            state.belief.refresh_mission_probability(
                scenario, set(reachability.reachable_subnets)
            )
        state.last_entropy = belief_entropy(state.belief)
        state.last_voi_scores = score_legal_actions(state, scenario)

    new_hosts = max(state.knowledge.host_count() - hosts_before, 0)
    new_services = max(state.knowledge.service_count() - services_before, 0)

    prev_critical = state.last_critical_coverage
    cov = compute_coverage(state.knowledge, reachability, scenario)
    current_critical = float(cov.get("critical", 0.0))
    if current_critical >= 1.0 and state.critical_discovery_step is None:
        state.critical_discovery_step = state.steps
    steps_after_critical = 0
    if state.critical_discovery_step is not None:
        steps_after_critical = max(state.steps - state.critical_discovery_step, 0)
    state.last_critical_coverage = current_critical

    threshold = scenario.objective_spec.confidence_threshold
    if (
        state.belief is not None
        and state.belief.mission_probability >= threshold
        and state.mission_sufficiency_step is None
    ):
        state.mission_sufficiency_step = state.steps

    detection_penalty = 0
    det_model = getattr(scenario, "detection_model", None)
    if (
        det_model is not None
        and det_model.enabled
        and action.type in (ActionType.HOST_DISCOVERY, ActionType.SERVICE_SCAN, ActionType.SUBNET_DISCOVERY)
        and not blocked
    ):
        state.alert_count += det_model.alerts_per_scan
        if state.alert_count > det_model.alert_threshold:
            over = state.alert_count - det_model.alert_threshold
            detection_penalty = det_model.budget_penalty_per_alert
            state.budget_remaining -= detection_penalty
            state.detection_penalties += detection_penalty

    reward_breakdown_v2: RewardBreakdownV2 | None = None
    if scenario.uses_v2_instrument and scenario.reward_profile.startswith("reward_v2"):
        reward_breakdown_v2 = compute_reward_v2(
            scenario=scenario,
            action=action,
            new_hosts=new_hosts,
            new_services=new_services,
            subnets_unlocked=subnets_unlocked,
            blocked=blocked,
            belief_before=belief_before,
            belief_after=state.belief,
            reachability=reachability,
            mission_sufficiency_step=state.mission_sufficiency_step,
            steps=state.steps,
        )
        reward = reward_breakdown_v2.to_v1_breakdown()
    else:
        reward = compute_reward(
            scenario=scenario,
            action=action,
            new_hosts=new_hosts,
            new_services=new_services,
            subnets_unlocked=subnets_unlocked,
            blocked=blocked,
            knowledge=state.knowledge,
            reachability=reachability,
            prev_critical_coverage=prev_critical,
            steps_after_critical=steps_after_critical,
        )
    state.total_reward += reward.total

    terminated = state.budget_remaining <= 0

    metadata: dict = {
        "new_facts": new_facts,
        "new_hosts": new_hosts,
        "new_services": new_services,
        "blocked": blocked,
        "invalid": False,
        "terminated": terminated,
        "subnet": action.target_subnet,
        "hosts": list(state.knowledge.discovered_hosts.keys()),
        "subnets_unlocked": subnets_unlocked,
        "phantom_hosts_filtered": phantom_hosts_filtered,
        "knowledge_objects_revealed": knowledge_objects_revealed,
        "information_unlocks_fired": information_unlocks_fired,
        "alert_count": state.alert_count,
        "detection_penalty": detection_penalty,
    }
    if belief_before is not None and state.belief is not None:
        metadata["belief_entropy_delta"] = entropy_delta(belief_before, state.belief)
        metadata["mission_probability"] = state.belief.mission_probability
        metadata["marginal_voi"] = marginal_voi_at_stop(state, scenario)
    if reward_breakdown_v2 is not None:
        metadata["reward_v2"] = {
            "intrinsic_info": reward_breakdown_v2.intrinsic_info,
            "extrinsic_mission": reward_breakdown_v2.extrinsic_mission,
            "extrinsic_facts": reward_breakdown_v2.extrinsic_facts,
            "stop_bonus": reward_breakdown_v2.stop_bonus,
            "total": reward_breakdown_v2.total,
        }
    if scan_xml_path is not None:
        metadata["scan_xml_path"] = scan_xml_path
    if scan_result_obj is not None:
        if scan_result_obj.fixture_id:
            metadata["scan_fixture_id"] = scan_result_obj.fixture_id
        metadata["scan_backend_mode"] = scan_result_obj.backend_mode
        metadata["_scan_result"] = scan_result_obj

    return StepResult(
        action=action,
        observation=_observation(state, scenario, observation_encoder=observation_encoder),
        reward=reward.total,
        reward_breakdown=reward,
        terminated=terminated,
        truncated=False,
        metadata=metadata,
    )


def step_scan(
    *,
    xml_path: str | Path,
    state: EnvState | None = None,
    scenario: Scenario | None = None,
    target_subnet: str = "dmz",
) -> StepResult:
    """Backward-compatible FP-10 service scan step."""
    action = Action(type=ActionType.SERVICE_SCAN, target_subnet=target_subnet)
    return step(action, state=state, scenario=scenario, xml_path=xml_path)
