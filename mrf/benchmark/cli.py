"""mrf-benchmark CLI — validate and capture benchmark packages."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from mrf.benchmark.capture import capture_fixtures
from mrf.benchmark.validate import validate_benchmark, validate_live_deployment, write_validation_report
from mrf.config import load_scenario_by_id

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _default_validation_path(scenario_id: str) -> Path:
    return _REPO_ROOT / "docs" / "generated" / "scenarios" / f"{scenario_id}_validation.md"


def cmd_validate(args: argparse.Namespace) -> int:
    if getattr(args, "check_protocol", None):
        from mrf.benchmark.validate import validate_protocol_conformance

        issues = validate_protocol_conformance(args.check_protocol)
        errors = [i for i in issues if i.level == "error"]
        for issue in issues:
            stream = sys.stderr if issue.level == "error" else sys.stdout
            print(f"  {issue.level.upper()} [{issue.code}]: {issue.message}", file=stream)
        print(f"Protocol check: {'PASS' if not errors else 'FAIL'} ({len(errors)} errors)")
        return 0 if not errors else 1

    if not args.scenario_id:
        print("scenario_id required unless --check-protocol is set", file=sys.stderr)
        return 2

    scenario = load_scenario_by_id(args.scenario_id)
    result = validate_benchmark(scenario)

    if args.live:
        live_issues, live_probe = validate_live_deployment(scenario)
        result.issues.extend(live_issues)
        result.live_probe = live_probe
        result.passed = result.passed and not any(i.level == "error" for i in live_issues)

    out = Path(args.output) if args.output else _default_validation_path(scenario.id)
    write_validation_report(result, out)
    print(f"Validation report: {out}")
    print(f"Passed: {result.passed} ({len(result.errors)} errors, {len(result.warnings)} warnings)")

    if result.errors:
        for issue in result.errors:
            print(f"  ERROR [{issue.code}]: {issue.message}", file=sys.stderr)
    if result.warnings:
        for issue in result.warnings:
            print(f"  WARN [{issue.code}]: {issue.message}")

    return 0 if result.passed else 1


def cmd_capture(args: argparse.Namespace) -> int:
    scenario = load_scenario_by_id(args.scenario_id)
    try:
        captured = capture_fixtures(
            scenario,
            deploy=not args.no_deploy,
            teardown=args.teardown,
        )
    except (RuntimeError, subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"Capture failed: {exc}", file=sys.stderr)
        return 1

    for result in captured:
        print(f"Captured {result.subnet}: {result.output_file.name} ({result.host_count} hosts)")
    print("Re-run: describe-scenario", scenario.id)
    return 0


def cmd_parity(args: argparse.Namespace) -> int:
    from mrf.benchmark.parity import write_parity_report

    out = Path(args.output) if args.output else _REPO_ROOT / "results" / f"parity_{args.scenario_id}.md"
    path = write_parity_report(args.scenario_id, out)
    print(f"Parity report: {path}")
    return 0


def cmd_sweep(args: argparse.Namespace) -> int:
    from mrf.benchmark.sweep import SweepConfig, run_sweep

    cfg = SweepConfig.from_yaml(args.config)
    if args.force or args.skip_train:
        cfg = SweepConfig(
            id=cfg.id,
            output_root=cfg.output_root,
            scenarios=cfg.scenarios,
            seed=cfg.seed,
            backend_mode=cfg.backend_mode,
            training_episodes=cfg.training_episodes,
            training_hyperparameters=cfg.training_hyperparameters,
            skip_train=cfg.skip_train or args.skip_train,
            force=cfg.force or args.force,
            source_path=cfg.source_path,
        )
    result = run_sweep(cfg)
    print(f"Sweep complete: {cfg.output_root}")
    print(f"  comparison: {cfg.output_root / 'comparison.csv'}")
    print(f"  steps:      {cfg.output_root / 'steps_long.csv'}")
    if result.errors:
        for err in result.errors:
            print(f"  ERROR: {err}", file=sys.stderr)
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mrf-benchmark", description="Benchmark package tools")
    sub = parser.add_subparsers(dest="command", required=True)

    validate_p = sub.add_parser("validate", help="Run static (and optional live) benchmark validation")
    validate_p.add_argument("scenario_id", nargs="?", help="Scenario id (e.g. tiny_office)")
    validate_p.add_argument("--live", action="store_true", help="Include live Docker health checks")
    validate_p.add_argument("--output", help="Validation report output path")
    validate_p.add_argument(
        "--check-protocol",
        metavar="PROTOCOL_YAML",
        help="Verify scenario/checkpoint SHAs against confirmatory protocol (no scenario_id required)",
    )
    validate_p.set_defaults(func=cmd_validate)

    capture_p = sub.add_parser("capture-fixtures", help="Deploy and capture live Nmap fixtures")
    capture_p.add_argument("scenario_id", help="Scenario id")
    capture_p.add_argument("--no-deploy", action="store_true", help="Skip deploy (range already up)")
    capture_p.add_argument("--teardown", action="store_true", help="Run docker compose down after capture")
    capture_p.set_defaults(func=cmd_capture)

    parity_p = sub.add_parser("parity", help="Compare offline fixture vs live scan hashes")
    parity_p.add_argument("scenario_id")
    parity_p.add_argument("--output", help="Output markdown path")
    parity_p.set_defaults(func=cmd_parity)

    sweep_p = sub.add_parser("sweep", help="Comparable strategy runs across scenarios (analysis CSVs)")
    sweep_p.add_argument(
        "config",
        nargs="?",
        default="experiments/sweeps/benchmark_v1.yaml",
        help="Sweep YAML (default: experiments/sweeps/benchmark_v1.yaml)",
    )
    sweep_p.add_argument("--force", action="store_true", help="Delete output root and re-run")
    sweep_p.add_argument("--skip-train", action="store_true", help="Skip training; eval existing checkpoints")
    sweep_p.set_defaults(func=cmd_sweep)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
