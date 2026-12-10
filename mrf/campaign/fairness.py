"""Checks that learner comparisons share the same experiment setup."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from envs.encoders import DEFAULT_OBSERVATION_ENCODER
from mrf.campaign.config import CampaignConfig
from mrf.config import load_scenario_by_id

LEARNER_STRATEGIES = frozenset({"q_learning", "dqn"})
BASELINE_STRATEGIES = frozenset({"no_recon", "heuristic", "human"})


@dataclass
class FairnessViolation:
    code: str
    message: str
    severity: str = "error"


@dataclass
class FairnessReport:
    passed: bool
    violations: list[FairnessViolation] = field(default_factory=list)
    warnings: list[FairnessViolation] = field(default_factory=list)
    checks_run: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "violations": [v.__dict__ for v in self.violations],
            "warnings": [w.__dict__ for w in self.warnings],
            "checks_run": self.checks_run,
        }


def _load_research_block(source_path: Path) -> dict[str, Any]:
    if not source_path.is_file():
        return {}
    raw = yaml.safe_load(source_path.read_text(encoding="utf-8")) or {}
    research = raw.get("research")
    return research if isinstance(research, dict) else {}


def _encoder_is_iv(research: dict[str, Any]) -> bool:
    variables = research.get("variables") or []
    if not isinstance(variables, list):
        return False
    normalized = {str(v).lower().replace("-", "_") for v in variables}
    return bool(normalized & {"observation_encoder", "encoder", "obs_encoder"})


def _seed_sets(config: CampaignConfig) -> dict[str, tuple[int, ...]]:
    out: dict[str, tuple[int, ...]] = {}
    for spec in config.strategies:
        if spec.scripted:
            continue
        out[spec.strategy] = spec.seeds
    return out


def _checkpoint_encoder(checkpoint: Path) -> str | None:
    if not checkpoint.is_file():
        return None
    payload = json.loads(checkpoint.read_text(encoding="utf-8"))
    enc = payload.get("observation_encoder") or payload.get("network", {}).get("observation_encoder")
    if enc:
        return str(enc)
    if payload.get("strategy") == "dqn":
        return None
    return DEFAULT_OBSERVATION_ENCODER


def validate_learner_fairness(
    config: CampaignConfig,
    *,
    research: dict[str, Any] | None = None,
) -> FairnessReport:
    """Assert identical comparison contract across learner arms."""
    report = FairnessReport(passed=True)
    research = research if research is not None else _load_research_block(config.source_path)
    encoder_iv = _encoder_is_iv(research)
    encoder_per_learner = encoder_iv or bool(research.get("encoder_per_learner"))

    scenario = load_scenario_by_id(config.scenario_id)
    report.checks_run.append("scenario_loaded")

    if len(config.backends) != 1:
        report.violations.append(
            FairnessViolation(
                "multiple_backends",
                f"fair learner comparison requires exactly one backend; got {config.backends}",
            )
        )
    elif config.backends[0] != "offline_fixture":
        report.warnings.append(
            FairnessViolation(
                "non_fixture_backend",
                f"backend {config.backends[0]!r} may introduce sim-to-real confounds",
                severity="warning",
            )
        )
    report.checks_run.append("single_backend")

    reward_keys = tuple(sorted(scenario.reward_weights.keys()))
    cost_keys = tuple(sorted(scenario.action_costs.keys()))
    report.checks_run.append("reward_and_action_space")
    if not reward_keys:
        report.violations.append(
            FairnessViolation("missing_reward_weights", "scenario has no reward_weights")
        )
    if not cost_keys:
        report.violations.append(
            FairnessViolation("missing_action_costs", "scenario has no action_costs")
        )

    seed_sets = _seed_sets(config)
    if seed_sets:
        unique_sets = {s for s in seed_sets.values()}
        if len(unique_sets) > 1:
            report.violations.append(
                FairnessViolation(
                    "seed_policy_mismatch",
                    f"non-scripted strategies must share seeds; got {seed_sets}",
                )
            )
        if not seed_sets:
            report.violations.append(
                FairnessViolation("empty_seed_policy", "no eval seeds configured")
            )
    report.checks_run.append("seed_policy")

    encoder_per_learner = encoder_iv or bool(research.get("encoder_per_learner"))

    learners = [s for s in config.strategies if s.strategy in LEARNER_STRATEGIES]
    encoders: set[str] = set()
    for spec in learners:
        if spec.checkpoint is None:
            continue
        ckpt_enc = _checkpoint_encoder(spec.checkpoint)
        if ckpt_enc:
            encoders.add(ckpt_enc)

    if len(learners) >= 2 and not encoder_per_learner:
        campaign_enc = config.observation_encoder or DEFAULT_OBSERVATION_ENCODER
        if encoders and len(encoders) > 1:
            report.violations.append(
                FairnessViolation(
                    "learner_encoder_mismatch",
                    f"learners must share observation_encoder unless encoder is IV; "
                    f"checkpoints encode {sorted(encoders)}",
                )
            )
        if encoders and campaign_enc not in encoders:
            report.violations.append(
                FairnessViolation(
                    "campaign_checkpoint_encoder_mismatch",
                    f"campaign observation_encoder={campaign_enc!r} != checkpoint encoders {sorted(encoders)}",
                )
            )
    report.checks_run.append("learner_encoder_parity")

    if not encoder_per_learner:
        for spec in config.strategies:
            if spec.strategy not in LEARNER_STRATEGIES or spec.checkpoint is None:
                continue
            ckpt_enc = _checkpoint_encoder(spec.checkpoint)
            if ckpt_enc is None:
                if spec.checkpoint.is_file():
                    report.warnings.append(
                        FairnessViolation(
                            "checkpoint_encoder_missing",
                            f"{spec.checkpoint.name} has no observation_encoder field",
                            severity="warning",
                        )
                    )
                continue
            expected = config.observation_encoder or DEFAULT_OBSERVATION_ENCODER
            if ckpt_enc != expected:
                report.violations.append(
                    FairnessViolation(
                        "checkpoint_encoder_drift",
                        f"{spec.strategy} checkpoint encoder {ckpt_enc!r} != campaign {expected!r}",
                    )
                )
    report.checks_run.append("checkpoint_encoder_match")

    for spec in config.strategies:
        if spec.checkpoint is None or not spec.checkpoint.is_file():
            if spec.strategy in LEARNER_STRATEGIES:
                report.warnings.append(
                    FairnessViolation(
                        "missing_learner_checkpoint",
                        f"{spec.strategy} checkpoint not present at preflight: {spec.checkpoint}",
                        severity="warning",
                    )
                )
            continue
        payload = json.loads(spec.checkpoint.read_text(encoding="utf-8"))
        ckpt_scenario = payload.get("scenario_id")
        if ckpt_scenario and ckpt_scenario != config.scenario_id:
            report.violations.append(
                FairnessViolation(
                    "checkpoint_scenario_mismatch",
                    f"{spec.strategy} trained on {ckpt_scenario!r}, campaign {config.scenario_id!r}",
                )
            )
    report.checks_run.append("checkpoint_scenario_match")

    if research.get("variables"):
        learner_vars = {str(v).lower() for v in research["variables"]}
        if "learner" in learner_vars and len(learners) < 2:
            report.warnings.append(
                FairnessViolation(
                    "learner_iv_underpowered",
                    "research.variables declares learner IV but fewer than two learner arms present",
                    severity="warning",
                )
            )
    report.checks_run.append("research_iv_consistency")

    report.violations = [v for v in report.violations if v.severity == "error"]
    report.warnings = [w for w in report.warnings if w.severity == "warning"]
    report.passed = len(report.violations) == 0
    return report


def write_fairness_report(report: FairnessReport, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(report.to_dict(), indent=2) + "\n",
        encoding="utf-8",
    )
    return output_path
