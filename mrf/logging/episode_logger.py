"""Episode logger. events.jsonl is the source of truth for metrics."""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, TextIO

from envs.action import Action, ActionType, valid_actions
from envs.state import EnvState
from envs.types import EpisodeResult, StepResult
from mrf.config import Scenario
from mrf.analysis.belief import belief_entropy, belief_sufficient_stats, scan_quality_vs_ground_truth
from mrf.executor.scan_backend import SCAN_ACTION_TYPES, ScanResult
from mrf.logging.coverage import compute_coverage
from mrf.logging.knowledge_delta import compute_knowledge_delta
from mrf.logging.paths import RUN_CONTEXT_EPISODE
from mrf.logging.provenance import collect_provenance
from mrf.logging.schema import (
    EVENT_EPISODE_FINISHED,
    EVENT_EPISODE_STARTED,
    EVENT_STEP_COMPLETED,
    SCHEMA_VERSION,
    SCHEMA_VERSION_RCA,
    build_event,
    utc_now_iso,
)

def _utc_timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")


def _scenario_sha256(scenario: Scenario) -> str:
    return hashlib.sha256(scenario.path.read_bytes()).hexdigest()


def _action_to_dict(action: Action | None) -> dict[str, Any] | None:
    if action is None:
        return None
    return {
        "type": action.type.value,
        "target_subnet": action.target_subnet,
        "target_host": action.target_host,
    }


def _discovered_host_ids(state: EnvState, scenario: Scenario) -> list[str]:
    ids: list[str] = []
    for ip in state.knowledge.discovered_hosts:
        host = scenario.hosts_by_ip.get(ip)
        if host is not None:
            ids.append(host.id)
    return sorted(ids)


def _build_episode_id(strategy: str | None, seed: int | None) -> str:
    ts = _utc_timestamp()
    if strategy is not None and seed is not None:
        return f"ep_{ts}_{strategy}_s{seed}"
    if strategy is not None:
        return f"ep_{ts}_{strategy}"
    return f"ep_{ts}"


class EpisodeLogger:
    """Research data factory — append-only episode artefacts under ``logs/``.

    Layout per episode:
        manifest.json   — index, provenance, scenario/checkpoint SHA256
        events.jsonl    — source of truth (StepCompleted payloads)
        replay.json     — action + scan refs for ReplayScanBackend
        scans/*.xml       — raw nmap output when a scan ran
        metrics.json      — derived (recomputable from events)

    Deliberately omitted from events: full observation vectors (recomputable from
    knowledge state), embedded experiment YAML (config SHA256 in experiment.json).

    ``run_id`` / ``run_dir`` are deprecated aliases for ``episode_id`` / ``episode_dir``.
    """

    def __init__(
        self,
        logs_root: Path | str,
        scenario: Scenario,
        *,
        strategy: str | None = None,
        seed: int | None = None,
        experiment_id: str | None = None,
        backend_mode: str = "offline_fixture",
        episode_id: str | None = None,
        run_context: str = RUN_CONTEXT_EPISODE,
        annotations: dict[str, Any] | None = None,
    ) -> None:
        self.logs_root = Path(logs_root)
        self.scenario = scenario
        self.strategy = strategy
        self.seed = seed
        self.experiment_id = experiment_id
        self.backend_mode = backend_mode
        self.run_context = run_context
        self.annotations = dict(annotations or {})
        self._rca_observations = bool(self.annotations.get("rca_observations"))
        self.episode_id = episode_id or _build_episode_id(strategy, seed)
        self.episode_dir = self.logs_root / self.episode_id
        self.episode_dir.mkdir(parents=True, exist_ok=True)
        (self.episode_dir / "scans").mkdir(exist_ok=True)

        self._event_id = 0
        self._step_index = 0
        self._started_at: datetime | None = None
        self._closed = False
        self._scan_count = 0
        self._pivot_count = 0
        self._redundant_action_count = 0
        self._facts_cumulative = 0
        self._critical_discovery_step: int | None = None
        self._replay_steps: list[dict[str, Any]] = []
        self._events_fp = self._open_events()

    @property
    def run_id(self) -> str:
        """Backward-compatible alias for episode_id."""
        return self.episode_id

    @property
    def run_dir(self) -> Path:
        """Backward-compatible alias for episode_dir."""
        return self.episode_dir

    def _open_events(self) -> TextIO:
        return open(self.episode_dir / "events.jsonl", "a", encoding="utf-8")

    def _append_event(self, event: dict[str, Any]) -> None:
        self._events_fp.write(json.dumps(event, sort_keys=True) + "\n")
        self._events_fp.flush()

    def _write_json(self, filename: str, data: dict[str, Any]) -> None:
        path = self.episode_dir / filename
        path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def _emit(
        self,
        event_type: str,
        step: int,
        payload: dict[str, Any],
    ) -> None:
        event = build_event(
            event_type=event_type,
            event_id=self._event_id,
            episode_id=self.episode_id,
            step=step,
            scenario_id=self.scenario.id,
            backend_mode=self.backend_mode,
            payload=payload,
            strategy=self.strategy,
            experiment_id=self.experiment_id,
            run_context=self.run_context,
            annotations=self.annotations,
        )
        self._append_event(event)
        self._event_id += 1

    def start_episode(self, state: EnvState) -> None:
        """Write manifest and EpisodeStarted event."""
        self._started_at = datetime.now(timezone.utc)
        reachability = state.reachability
        assert reachability is not None

        scenario_path = _scenario_rel_path(self.scenario)

        manifest: dict[str, Any] = {
            "schema_version": SCHEMA_VERSION_RCA if self._rca_observations else SCHEMA_VERSION,
            "episode_id": self.episode_id,
            "experiment_id": self.experiment_id,
            "strategy": self.strategy,
            "scenario_id": self.scenario.id,
            "scenario_path": scenario_path,
            "scenario_sha256": _scenario_sha256(self.scenario),
            "seed": self.seed,
            "backend_mode": self.backend_mode,
            "run_context": self.run_context,
            "status": "running",
            "started_at": self._started_at.isoformat().replace("+00:00", "Z"),
            "finished_at": None,
            "provenance": collect_provenance(),
            "artefacts": {
                "events": "events.jsonl",
                "replay": "replay.json",
                "scans": "scans/",
            },
        }
        if self.scenario.benchmark is not None:
            manifest["benchmark_version"] = self.scenario.benchmark.version
            manifest["benchmark_tier"] = self.scenario.benchmark.tier
        if self.annotations.get("checkpoint_sha256"):
            manifest["checkpoint_path"] = self.annotations.get("checkpoint_path")
            manifest["checkpoint_sha256"] = self.annotations["checkpoint_sha256"]
        if self.annotations:
            manifest["annotations"] = self.annotations
        if self.annotations.get("observation_encoder"):
            manifest["observation_encoder"] = self.annotations["observation_encoder"]
        self._write_json("manifest.json", manifest)

        self._emit(
            EVENT_EPISODE_STARTED,
            step=-1,
            payload={
                "action_budget": self.scenario.action_budget,
                "initial_reachable_subnets": sorted(reachability.reachable_subnets),
            },
        )

    def log_step(
        self,
        before_state: EnvState,
        result: StepResult,
        after_state: EnvState,
        *,
        scan_result: ScanResult | None = None,
        step_annotations: dict[str, Any] | None = None,
    ) -> None:
        """Record one StepCompleted event."""
        if result.action is None:
            return

        action = result.action
        reachability = after_state.reachability
        assert reachability is not None

        metadata = result.metadata
        invalid = bool(metadata.get("invalid", False))
        blocked = bool(metadata.get("blocked", False))
        valid = not invalid
        unlocked_list = _subnets_unlocked_delta(before_state, after_state)

        knowledge_delta = compute_knowledge_delta(
            before_state.knowledge,
            after_state.knowledge,
            self.scenario,
            subnets_unlocked=unlocked_list,
        )
        phantom_filtered = int(metadata.get("phantom_hosts_filtered", 0))
        if phantom_filtered:
            knowledge_delta["phantom_hosts_filtered"] = phantom_filtered

        redundant = (
            valid
            and action.type is not ActionType.STOP
            and not knowledge_delta["new_hosts"]
            and not knowledge_delta["new_services"]
            and not knowledge_delta["subnets_unlocked"]
            and not blocked
        )
        if redundant:
            self._redundant_action_count += 1

        scan_payload: dict[str, Any] | None = None
        scan_xml_rel: str | None = None
        if action.type in SCAN_ACTION_TYPES and valid and not blocked:
            self._scan_count += 1
            if scan_result is not None and scan_result.raw_xml:
                scan_filename = f"step_{self._step_index + 1:04d}.xml"
                scan_path = self.episode_dir / "scans" / scan_filename
                scan_path.parent.mkdir(parents=True, exist_ok=True)
                scan_path.write_text(scan_result.raw_xml, encoding="utf-8")
                scan_xml_rel = f"scans/{scan_filename}"
                scan_payload = {
                    "xml_path": scan_xml_rel,
                    "fixture_id": scan_result.fixture_id,
                    "backend_mode": scan_result.backend_mode,
                }
                if scan_result.scan_execution:
                    scan_payload["scan_execution"] = scan_result.scan_execution
                if scan_result.scan_duration_ms is not None:
                    scan_payload["scan_duration_ms"] = scan_result.scan_duration_ms
                if getattr(scan_result, "stochastic_applied", False):
                    scan_payload["stochastic_applied"] = True
                    scan_payload["detections_suppressed"] = getattr(
                        scan_result, "detections_suppressed", 0
                    )
                    scan_payload["false_positives_injected"] = getattr(
                        scan_result, "false_positives_injected", 0
                    )
                quality = scan_quality_vs_ground_truth(
                    scan_result.parsed_hosts,
                    self.scenario,
                    target_subnet=action.target_subnet,
                )
                scan_payload["scan_quality"] = quality
            elif metadata.get("scan_xml_path"):
                scan_payload = {
                    "xml_path": metadata.get("scan_xml_path"),
                    "fixture_id": metadata.get("scan_fixture_id"),
                    "backend_mode": metadata.get("scan_backend_mode", self.backend_mode),
                }
                scan_xml_rel = metadata.get("scan_xml_path")
        elif action.type in SCAN_ACTION_TYPES:
            scan_payload = None

        if action.type is ActionType.PIVOT and valid and not blocked:
            self._pivot_count += 1

        coverage = compute_coverage(after_state.knowledge, reachability, self.scenario)
        reward = result.reward_breakdown

        before_reachability = before_state.reachability
        assert before_reachability is not None
        coverage_before = compute_coverage(
            before_state.knowledge,
            before_reachability,
            self.scenario,
        )
        legal_actions = valid_actions(before_state, self.scenario)
        decision_context = {
            "valid_action_count": len(legal_actions),
            "valid_actions": [_action_to_dict(a) for a in legal_actions],
            "coverage_before": coverage_before,
        }

        facts_gained = (
            len(knowledge_delta.get("new_hosts", []))
            + len(knowledge_delta.get("new_services", []))
            + len(knowledge_delta.get("subnets_unlocked", []))
        )
        self._facts_cumulative += facts_gained
        information_plateau = (
            facts_gained == 0
            and valid
            and action.type in SCAN_ACTION_TYPES
        )
        step_outcome = {
            "coverage_delta": {
                "host": round(coverage.get("host", 0) - coverage_before.get("host", 0), 4),
                "service": round(coverage.get("service", 0) - coverage_before.get("service", 0), 4),
                "critical": round(coverage.get("critical", 0) - coverage_before.get("critical", 0), 4),
            },
            "facts_gained": facts_gained,
        }

        if coverage.get("critical", 0) >= 1.0 and self._critical_discovery_step is None:
            self._critical_discovery_step = self._step_index + 1

        belief_payload = {
            **belief_sufficient_stats(after_state, self.scenario),
            "entropy": belief_entropy(after_state, self.scenario),
        }
        agent_belief_payload: dict[str, Any] | None = None
        if after_state.belief is not None and self.scenario.uses_v2_instrument:
            from envs.belief.entropy import belief_entropy as agent_belief_entropy

            agent_belief_payload = {
                **after_state.belief.sufficient_stats(),
                "entropy": agent_belief_entropy(after_state.belief),
                "entropy_delta": metadata.get("belief_entropy_delta", 0.0),
                "mission_probability": after_state.belief.mission_probability,
            }

        step_payload: dict[str, Any] = {
            "action": _action_to_dict(action),
            "valid": valid,
            "blocked": blocked,
            "invalid": invalid,
            "error": metadata.get("error"),
            "action_cost": action.cost(self.scenario) if valid and action.type is not ActionType.STOP else 0,
            "knowledge_delta": knowledge_delta,
            "step_outcome": step_outcome,
            "belief_state": belief_payload,
            "agent_belief": agent_belief_payload,
            "marginal_voi": metadata.get("marginal_voi"),
            "cumulative": {
                "host_count": after_state.knowledge.host_count(),
                "service_count": after_state.knowledge.service_count(),
                "facts_discovered": self._facts_cumulative,
                "reachable_subnet_count": len(reachability.reachable_subnets),
                "discovered_host_ids": _discovered_host_ids(after_state, self.scenario),
                "scan_count": self._scan_count,
                "pivot_count": self._pivot_count,
            },
            "coverage": coverage,
            "reward": {
                "information": reward.information,
                "cost": reward.cost,
                "redundancy": reward.redundancy,
                "pivot": reward.pivot,
                "total": reward.total,
                "cumulative": after_state.total_reward,
            },
            "redundant": redundant,
            "terminated": result.terminated,
            "truncated": result.truncated,
            "budget_remaining": after_state.budget_remaining,
            "information_plateau": information_plateau,
            "decision_context": decision_context,
        }
        if step_annotations and step_annotations.get("heuristic_rule"):
            step_payload["heuristic_rule"] = step_annotations["heuristic_rule"]
        if step_annotations and step_annotations.get("q_learning_context"):
            step_payload["q_learning_context"] = step_annotations["q_learning_context"]
        if step_annotations and step_annotations.get("dqn_context"):
            step_payload["dqn_context"] = step_annotations["dqn_context"]
        if step_annotations and step_annotations.get("observation_vector") is not None:
            step_payload["observation_vector"] = step_annotations["observation_vector"]
        if step_annotations and step_annotations.get("decision_trace"):
            step_payload["decision_trace"] = step_annotations["decision_trace"]
        if action.type is ActionType.STOP:
            steps_after = None
            if self._critical_discovery_step is not None:
                steps_after = max((self._step_index + 1) - self._critical_discovery_step, 0)
            step_payload["stopping_context"] = {
                "coverage_at_stop": coverage,
                "steps_after_critical": steps_after,
            }
        if action.type in SCAN_ACTION_TYPES:
            step_payload["scan"] = scan_payload
        if metadata.get("knowledge_objects_revealed"):
            step_payload["knowledge_objects_revealed"] = list(metadata["knowledge_objects_revealed"])
        if metadata.get("information_unlocks_fired"):
            step_payload["information_unlocks_fired"] = list(metadata["information_unlocks_fired"])

        self._emit(EVENT_STEP_COMPLETED, step=self._step_index + 1, payload=step_payload)

        if valid:
            replay_entry: dict[str, Any] = {
                "step": self._step_index + 1,
                "action": _action_to_dict(action),
                "scan_xml": scan_xml_rel,
            }
            self._replay_steps.append(replay_entry)

        self._step_index += 1

    def finish_episode(
        self,
        state: EnvState,
        *,
        terminated: bool,
        truncated: bool,
        termination_reason: str,
    ) -> EpisodeResult:
        """Write EpisodeFinished, replay.json, and finalize manifest."""
        reachability = state.reachability
        assert reachability is not None

        finished_at = datetime.now(timezone.utc)
        duration_ms = 0
        if self._started_at is not None:
            duration_ms = int((finished_at - self._started_at).total_seconds() * 1000)

        discovered_ids = _discovered_host_ids(state, self.scenario)
        gt_hosts = set(self.scenario.ground_truth.get("hosts", []))
        undiscovered = sorted(gt_hosts - set(discovered_ids))
        final_coverage = compute_coverage(state.knowledge, reachability, self.scenario)

        replay_doc = {
            "schema_version": SCHEMA_VERSION,
            "episode_id": self.episode_id,
            "scenario_id": self.scenario.id,
            "scenario_sha256": _scenario_sha256(self.scenario),
            "backend_mode": self.backend_mode,
            "run_context": self.run_context,
            "annotations": self.annotations,
            "steps": self._replay_steps,
        }
        self._write_json("replay.json", replay_doc)

        finished_payload: dict[str, Any] = {
            "step_count": state.steps,
            "total_reward": state.total_reward,
            "duration_ms": duration_ms,
            "termination_reason": termination_reason,
            "terminated": terminated,
            "truncated": truncated,
            "final_coverage": final_coverage,
            "discovered_host_ids": discovered_ids,
            "undiscovered_host_ids": undiscovered,
            "reachable_subnets": sorted(reachability.reachable_subnets),
            "scan_count": self._scan_count,
            "pivot_count": self._pivot_count,
            "redundant_action_count": self._redundant_action_count,
            "replay_path": "replay.json",
        }
        if self.scenario.uses_information_dependencies:
            ko_ids: set[str] = set()
            for objs in state.knowledge.discovered_knowledge_objects.values():
                ko_ids.update(objs)
            finished_payload["knowledge_objects_revealed"] = sorted(ko_ids)
            finished_payload["knowledge_object_count"] = state.knowledge.knowledge_object_count()
            finished_payload["information_unlocks_fired"] = sorted(
                reachability.fired_unlocks if reachability.fired_unlocks else []
            )
        self._emit(
            EVENT_EPISODE_FINISHED,
            step=-1,
            payload=finished_payload,
        )

        manifest_path = self.episode_dir / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["finished_at"] = finished_at.isoformat().replace("+00:00", "Z")
        manifest["status"] = "finished"
        manifest["duration_ms"] = duration_ms
        self._write_json("manifest.json", manifest)

        return EpisodeResult(
            scenario_id=self.scenario.id,
            total_reward=state.total_reward,
            step_count=state.steps,
            terminated=terminated,
            truncated=truncated,
            run_id=self.episode_id,
            metadata={
                "run_dir": str(self.episode_dir),
                "episode_id": self.episode_id,
            },
        )

    def mark_failed(self, reason: str) -> None:
        """Set episode status to failed (partial run)."""
        manifest_path = self.episode_dir / "manifest.json"
        if not manifest_path.is_file():
            return
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["status"] = "failed"
        manifest["failure_reason"] = reason
        manifest["finished_at"] = utc_now_iso()
        self._write_json("manifest.json", manifest)

    def close(self) -> None:
        if self._closed:
            return
        self._events_fp.close()
        self._closed = True


def _scenario_rel_path(scenario: Scenario) -> str:
    from mrf.scenario.schema import repo_root_from_scenario_path

    repo_root = repo_root_from_scenario_path(scenario.path)
    try:
        return str(scenario.path.relative_to(repo_root))
    except ValueError:
        return str(scenario.path)


def _subnets_unlocked_delta(before: EnvState, after: EnvState) -> list[str]:
    before_r = before.reachability.reachable_subnets if before.reachability else set()
    after_r = after.reachability.reachable_subnets if after.reachability else set()
    return sorted(after_r - before_r)


def snapshot_state(state: EnvState) -> EnvState:
    """Deep copy env state for before/after logging."""
    return deepcopy(state)
