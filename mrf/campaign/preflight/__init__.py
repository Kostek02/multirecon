"""Preflight check suite for campaigns."""

from __future__ import annotations

import os
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from mrf.campaign.context import CampaignContext
from mrf.config import load_scenario_by_id
from mrf.logging.provenance import docker_daemon_running
from mrf.strategy.registry import get_strategy

Severity = Literal["error", "warning", "info"]


@dataclass
class CheckResult:
    check: str
    severity: Severity
    message: str
    passed: bool


@dataclass
class PreflightReport:
    passed: bool
    errors: list[CheckResult]
    warnings: list[CheckResult]
    info: list[CheckResult]
    checks_run: int
    duration_ms: int = 0

    def to_dict(self) -> dict:
        return {
            "passed": self.passed,
            "errors": [c.__dict__ for c in self.errors],
            "warnings": [c.__dict__ for c in self.warnings],
            "info": [c.__dict__ for c in self.info],
            "checks_run": self.checks_run,
            "duration_ms": self.duration_ms,
        }


class PreflightSuite:
    def run(self, ctx: CampaignContext) -> PreflightReport:
        import time

        start = time.monotonic()
        results: list[CheckResult] = []

        results.append(self._check_python_version())
        results.append(self._check_output_writable(ctx))
        results.append(self._check_campaign_collision(ctx))
        results.append(self._check_scenario_exists(ctx))
        results.append(self._check_strategies(ctx))
        results.append(self._check_checkpoints(ctx))
        results.extend(self._check_checkpoint_scenario_match(ctx))
        results.append(self._check_fixture_manifest_sha(ctx))
        results.append(self._check_disk_space(ctx))
        results.append(self._check_git_dirty(ctx))
        results.append(self._check_docker(ctx))
        results.append(self._check_nmap(ctx))
        results.append(self._check_matplotlib(ctx))

        if ctx.config.benchmark.validate:
            results.extend(self._check_benchmark(ctx))

        if ctx.config.protocol_path:
            results.extend(self._check_protocol(ctx))

        if ctx.config.parity.check and "live" in ctx.config.backends:
            results.extend(self._check_parity(ctx))

        if ctx.config.training and not ctx.skip_train:
            results.append(self._check_training_config(ctx))

        results.extend(self._check_learner_fairness(ctx))

        errors = [r for r in results if r.severity == "error" and not r.passed]
        warnings = [r for r in results if r.severity == "warning" and not r.passed]
        info = [r for r in results if r.severity == "info"]
        duration = int((time.monotonic() - start) * 1000)
        return PreflightReport(
            passed=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            info=info,
            checks_run=len(results),
            duration_ms=duration,
        )

    def _check_python_version(self) -> CheckResult:
        ok = sys.version_info >= (3, 10)
        return CheckResult("PythonVersion", "error", "Python >= 3.10 required", ok)

    def _check_output_writable(self, ctx: CampaignContext) -> CheckResult:
        parent = ctx.output_root.parent
        parent.mkdir(parents=True, exist_ok=True)
        ok = os.access(parent, os.W_OK)
        return CheckResult("OutputDirWritable", "error", f"cannot write to {parent}", ok)

    def _check_campaign_collision(self, ctx: CampaignContext) -> CheckResult:
        if ctx.force or ctx.resume:
            return CheckResult("CampaignIdCollision", "error", "ok", True)
        if ctx.output_root.is_dir() and (ctx.output_root / ".campaign_state.json").is_file():
            state_status = (ctx.load_state() or {}).get("status")
            if state_status == "completed":
                return CheckResult(
                    "CampaignIdCollision",
                    "error",
                    f"output exists: {ctx.output_root} (use --force or --resume)",
                    False,
                )
        return CheckResult("CampaignIdCollision", "error", "ok", True)

    def _check_scenario_exists(self, ctx: CampaignContext) -> CheckResult:
        try:
            load_scenario_by_id(ctx.config.scenario_id)
            return CheckResult("ScenarioExists", "error", "ok", True)
        except Exception as exc:
            return CheckResult("ScenarioExists", "error", str(exc), False)

    def _check_strategies(self, ctx: CampaignContext) -> CheckResult:
        for spec in ctx.config.strategies:
            try:
                if spec.strategy in ("q_learning", "dqn"):
                    # Checkpoint-backed RL strategies; existence checked separately.
                    continue
                get_strategy(spec.strategy)
            except Exception as exc:
                return CheckResult("StrategyRegistered", "error", str(exc), False)
        return CheckResult("StrategyRegistered", "error", "ok", True)

    def _check_checkpoints(self, ctx: CampaignContext) -> CheckResult:
        training = ctx.config.training
        defer_to_train = (
            training is not None
            and not ctx.skip_train
            and training.policy in {"if_missing", "always"}
        )
        for spec in ctx.config.strategies:
            if spec.strategy in ("q_learning", "dqn"):
                if spec.checkpoint is None or not spec.checkpoint.is_file():
                    if defer_to_train:
                        continue
                    return CheckResult(
                        "CheckpointExists",
                        "error",
                        f"checkpoint missing for {spec.strategy}: {spec.checkpoint}",
                        False,
                    )
        return CheckResult("CheckpointExists", "error", "ok", True)

    def _check_checkpoint_scenario_match(self, ctx: CampaignContext) -> list[CheckResult]:
        import json

        results: list[CheckResult] = []
        for spec in ctx.config.strategies:
            if spec.checkpoint is None or not spec.checkpoint.is_file():
                continue
            payload = json.loads(spec.checkpoint.read_text(encoding="utf-8"))
            ckpt_scenario = payload.get("scenario_id")
            if ckpt_scenario and ckpt_scenario != ctx.config.scenario_id:
                results.append(
                    CheckResult(
                        "CheckpointScenarioMatch",
                        "error",
                        f"checkpoint scenario {ckpt_scenario!r} != campaign {ctx.config.scenario_id!r}",
                        False,
                    )
                )
        if not results:
            results.append(CheckResult("CheckpointScenarioMatch", "error", "ok", True))
        return results

    def _check_fixture_manifest_sha(self, ctx: CampaignContext) -> CheckResult:
        import json

        from mrf.logging.provenance import file_sha256

        scenario = load_scenario_by_id(ctx.config.scenario_id)
        if scenario.fixtures_dir is None:
            return CheckResult("FixtureManifestSHA", "warning", "skipped (no fixtures)", True)
        manifest_path = scenario.fixtures_dir / "manifest.json"
        if not manifest_path.is_file():
            return CheckResult("FixtureManifestSHA", "warning", "fixtures/manifest.json missing", False)
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return CheckResult("FixtureManifestSHA", "error", "invalid fixtures/manifest.json", False)
        recorded = manifest.get("scenario_sha256")
        if not recorded or recorded in ("bootstrap", "pending"):
            return CheckResult(
                "FixtureManifestSHA",
                "warning",
                "scenario_sha256 not stamped (run mrf-benchmark refresh-registry)",
                False,
            )
        actual = file_sha256(scenario.path)
        if recorded != actual:
            return CheckResult(
                "FixtureManifestSHA",
                "error",
                f"fixture manifest SHA mismatch for {ctx.config.scenario_id}",
                False,
            )
        return CheckResult("FixtureManifestSHA", "error", "ok", True)

    def _check_disk_space(self, ctx: CampaignContext) -> CheckResult:
        min_bytes = 500 * 1024 * 1024
        target = ctx.output_root.parent
        target.mkdir(parents=True, exist_ok=True)
        usage = shutil.disk_usage(target)
        ok = usage.free >= min_bytes
        free_mb = usage.free // (1024 * 1024)
        return CheckResult(
            "DiskSpaceAvailable",
            "warning",
            f"{free_mb}MB free on {target} (recommend >=500MB)",
            ok,
        )

    def _check_git_dirty(self, ctx: CampaignContext) -> CheckResult:
        from mrf.logging.provenance import git_dirty_tree

        if ctx.config.phase != "confirmatory":
            return CheckResult("GitDirtyTree", "info", "skipped (not confirmatory)", True)
        dirty = git_dirty_tree()
        if dirty:
            return CheckResult(
                "GitDirtyTree",
                "warning",
                "uncommitted changes in working tree",
                False,
            )
        return CheckResult("GitDirtyTree", "info", "clean working tree", True)

    def _check_docker(self, ctx: CampaignContext) -> CheckResult:
        if "live" not in ctx.config.backends:
            return CheckResult("DockerReachable", "error", "skipped", True)
        ok = docker_daemon_running()
        return CheckResult("DockerReachable", "error", "Docker daemon not reachable", ok)

    def _check_nmap(self, ctx: CampaignContext) -> CheckResult:
        if "live" not in ctx.config.backends:
            return CheckResult("NmapOnPath", "error", "skipped", True)
        ok = shutil.which("nmap") is not None
        return CheckResult("NmapOnPath", "error", "nmap not on PATH", ok)

    def _check_matplotlib(self, ctx: CampaignContext) -> CheckResult:
        if ctx.skip_figures or not ctx.config.outputs.figures:
            return CheckResult("MatplotlibAvailable", "warning", "skipped", True)
        try:
            import matplotlib  # noqa: F401

            return CheckResult("MatplotlibAvailable", "warning", "ok", True)
        except ImportError:
            return CheckResult("MatplotlibAvailable", "warning", "matplotlib not installed", False)

    def _check_benchmark(self, ctx: CampaignContext) -> list[CheckResult]:
        from mrf.benchmark.validate import validate_benchmark, validate_live_deployment

        results: list[CheckResult] = []
        scenario = load_scenario_by_id(ctx.config.scenario_id)
        bench = validate_benchmark(scenario)
        for err in bench.errors:
            results.append(CheckResult("BenchmarkTierA", "error", f"{err.code}: {err.message}", False))
        for warn in bench.warnings:
            results.append(CheckResult("BenchmarkTierA", "warning", f"{warn.code}: {warn.message}", False))
        if bench.passed and not bench.errors:
            results.append(CheckResult("BenchmarkTierA", "error", "ok", True))

        expected_tier = ctx.config.benchmark.tier
        if expected_tier and scenario.benchmark:
            actual_tier = scenario.benchmark.tier
            if actual_tier != expected_tier:
                results.append(
                    CheckResult(
                        "BenchmarkTierMatch",
                        "error",
                        f"scenario tier {actual_tier!r} != campaign benchmark.tier {expected_tier!r}",
                        False,
                    )
                )
            else:
                results.append(CheckResult("BenchmarkTierMatch", "error", "ok", True))

        if ctx.config.benchmark.require_oracle_path:
            if not bench.oracle_path:
                results.append(
                    CheckResult(
                        "OraclePathRequired",
                        "error",
                        "benchmark.require_oracle_path set but oracle path is empty",
                        False,
                    )
                )
            else:
                results.append(CheckResult("OraclePathRequired", "error", "ok", True))

        if "live" in ctx.config.backends and not ctx.config.live.auto_deploy:
            live_issues, _ = validate_live_deployment(scenario)
            for issue in live_issues:
                sev: Severity = "error" if issue.level == "error" else "warning"
                results.append(
                    CheckResult("LiveDeploymentHealthy", sev, f"{issue.code}: {issue.message}", issue.level != "error")
                )
        elif "live" in ctx.config.backends and ctx.config.live.auto_deploy:
            results.append(
                CheckResult(
                    "LiveDeploymentHealthy",
                    "info",
                    "deferred (live.auto_deploy will reset stack before episodes)",
                    True,
                )
            )
        return results

    def _check_protocol(self, ctx: CampaignContext) -> list[CheckResult]:
        from mrf.benchmark.validate import validate_protocol_conformance

        results: list[CheckResult] = []
        path = ctx.config.protocol_path
        if path is None or not path.is_file():
            return [CheckResult("ProtocolConformance", "error", f"protocol not found: {path}", False)]
        for issue in validate_protocol_conformance(path):
            sev: Severity = "error" if issue.level == "error" else "warning"
            ok = issue.level != "error"
            results.append(CheckResult("ProtocolConformance", sev, f"{issue.code}: {issue.message}", ok))
        if not results:
            results.append(CheckResult("ProtocolConformance", "error", "ok", True))
        return results

    def _check_parity(self, ctx: CampaignContext) -> list[CheckResult]:
        from mrf.benchmark.parity import compare_fixture_live_scan
        from mrf.config import load_scenario_by_id

        # auto_deploy runs after preflight — live Nmap here hangs on empty nets.
        if "live" in ctx.config.backends and ctx.config.live.auto_deploy:
            return [
                CheckResult(
                    "FixtureLiveParity",
                    "info",
                    "deferred until after live.auto_deploy (preflight has no stack yet)",
                    True,
                )
            ]

        results: list[CheckResult] = []
        scenario_id = ctx.config.scenario_id
        scenario = load_scenario_by_id(scenario_id)
        subnets = sorted(scenario.ground_truth.get("scan_ranges", {}).keys())
        if not subnets:
            subnets = ["dmz"]
        for subnet in subnets:
            try:
                row = compare_fixture_live_scan(scenario_id, subnet=subnet)
                ok = bool(row.get("hashes_match"))
                msg = f"parity {subnet}: match" if ok else f"parity {subnet}: hash mismatch"
                results.append(CheckResult("FixtureLiveParity", "warning", msg, ok))
            except Exception as exc:
                results.append(CheckResult("FixtureLiveParity", "warning", f"{subnet}: {exc}", False))
        return results

    def _check_training_config(self, ctx: CampaignContext) -> CheckResult:
        training = ctx.config.training
        if training is None:
            return CheckResult("TrainingConfigValid", "error", "ok", True)
        # Freeze eval: training.policy never — no training YAML required.
        policy = getattr(training, "policy", None)
        if training.config_path is None:
            if policy in (None, "never"):
                return CheckResult("TrainingConfigValid", "error", "ok (policy=never)", True)
            return CheckResult(
                "TrainingConfigValid",
                "error",
                f"training.config_path missing for policy={policy!r}",
                False,
            )
        if not training.config_path.is_file():
            return CheckResult("TrainingConfigValid", "error", f"missing: {training.config_path}", False)
        try:
            from mrf.rl.config import load_training_config

            load_training_config(training.config_path)
            return CheckResult("TrainingConfigValid", "error", "ok", True)
        except Exception as exc:
            return CheckResult("TrainingConfigValid", "error", str(exc), False)

    def _check_learner_fairness(self, ctx: CampaignContext) -> list[CheckResult]:
        from mrf.campaign.fairness import validate_learner_fairness, write_fairness_report

        report = validate_learner_fairness(ctx.config)
        trace_dir = ctx.campaign_trace_dir
        trace_dir.mkdir(parents=True, exist_ok=True)
        write_fairness_report(report, trace_dir / "fairness_report.json")

        results: list[CheckResult] = []
        for violation in report.violations:
            results.append(
                CheckResult(
                    "LearnerFairness",
                    "error",
                    f"{violation.code}: {violation.message}",
                    False,
                )
            )
        for warning in report.warnings:
            results.append(
                CheckResult(
                    "LearnerFairness",
                    "warning",
                    f"{warning.code}: {warning.message}",
                    False,
                )
            )
        if not report.violations and not report.warnings:
            results.append(CheckResult("LearnerFairness", "error", "ok", True))
        elif report.passed and report.warnings:
            results.append(CheckResult("LearnerFairness", "error", "ok with warnings", True))
        return results
