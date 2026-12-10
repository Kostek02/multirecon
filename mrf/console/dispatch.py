"""Dispatch menu actions to existing MultiRecon CLIs."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

from mrf.console.env_check import format_check_report, repo_root, run_all_checks
from mrf.console.status import (
    FrameworkStatus,
    describe_experiment_config_label,
    list_experiment_configs,
    list_scenario_ids,
    list_training_configs,
)

_PROTOCOL = "experiments/protocols/confirmatory_v3_0_0.yaml"


def _resolve_cli(name: str) -> list[str]:
    path = shutil.which(name)
    if path:
        return [path]
    scripts = repo_root() / "scripts" / name
    if scripts.is_file():
        return [sys.executable, str(scripts)]
    return [name]


def run_subprocess(cmd: list[str], *, cwd: Path | None = None) -> int:
    root = cwd or repo_root()
    result = subprocess.run(cmd, cwd=root, check=False)
    return int(result.returncode)


def _pick_index(prompt: str, count: int, *, allow_all: bool = False) -> int | None:
    if count == 0:
        print("Nothing available.")
        return None
    extra = " (or 'all')" if allow_all else ""
    raw = input(f"{prompt} [1-{count}{extra}]: ").strip().lower()
    if allow_all and raw == "all":
        return -1
    if not raw.isdigit():
        print("Invalid selection.")
        return None
    index = int(raw)
    if index < 1 or index > count:
        print("Invalid selection.")
        return None
    return index - 1


def _pick_scenario(status: FrameworkStatus) -> str | None:
    if not status.scenarios:
        print("No scenarios found.")
        return None
    for index, scenario in enumerate(status.scenarios, start=1):
        print(f"  {index}. {scenario.title} ({scenario.scenario_id})")
    picked = _pick_index("Scenario", len(status.scenarios))
    if picked is None:
        return None
    return status.scenarios[picked].scenario_id


def action_validate_installation() -> int:
    checks = run_all_checks()
    print(format_check_report(checks))
    if any(c.severity == "critical" and not c.passed for c in checks):
        return 1
    return 0


def action_validate_benchmarks(status: FrameworkStatus) -> int:
    print("Validate benchmarks")
    print("  1. Single scenario")
    print("  2. All scenarios")
    print("  3. Confirmatory protocol")
    choice = input("Choice [1-3]: ").strip()
    benchmark = _resolve_cli("mrf-benchmark")
    root = repo_root()
    if choice == "3":
        protocol = root / _PROTOCOL
        if not protocol.is_file():
            print(f"Protocol not found: {protocol}")
            return 1
        return run_subprocess(benchmark + ["validate", "--check-protocol", str(protocol)])
    if choice == "2":
        code = 0
        for scenario_id in list_scenario_ids(root):
            print(f"\n--- {scenario_id} ---")
            rc = run_subprocess(benchmark + ["validate", scenario_id])
            if rc != 0:
                code = rc
        return code
    scenario_id = _pick_scenario(status)
    if scenario_id is None:
        return 1
    live = input("Include live probe? [y/N]: ").strip().lower()
    cmd = benchmark + ["validate", scenario_id]
    if live == "y":
        cmd.append("--live")
    return run_subprocess(cmd)


def action_deploy_scenario(status: FrameworkStatus) -> int:
    scenario_id = _pick_scenario(status)
    if scenario_id is None:
        return 1
    down = input("Teardown instead of deploy? [y/N]: ").strip().lower() == "y"
    cmd = _resolve_cli("mrf-reset") + [scenario_id]
    if down:
        cmd.append("--down")
    return run_subprocess(cmd)


def action_run_experiment() -> int:
    configs = list_experiment_configs(repo_root())
    if not configs:
        print("No experiment YAML files in experiments/.")
        return 1
    for index, path in enumerate(configs, start=1):
        label = describe_experiment_config_label(path)
        print(f"  {index}. {path.name}{label}")
    picked = _pick_index("Experiment config", len(configs))
    if picked is None:
        return 1
    config = configs[picked]
    return run_subprocess(_resolve_cli("mrf-run") + ["campaign", str(config)])


def action_train_rl() -> int:
    configs = list_training_configs(repo_root())
    if not configs:
        print("No *_qlearning.yaml configs in experiments/.")
        return 1
    for index, path in enumerate(configs, start=1):
        label = describe_experiment_config_label(path)
        print(f"  {index}. {path.name}{label}")
    picked = _pick_index("Training config", len(configs))
    if picked is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-train") + [str(configs[picked])])


def _list_experiment_ids(root: Path) -> list[str]:
    ids = sorted(p.parent.name for p in root.glob("results/*/summary.json"))
    ids += sorted(p.parent.parent.name for p in root.glob("results/*/metrics/summary.json"))
    ids += sorted(p.parent.name for p in root.glob("results/*/manifest.json"))
    logs_ids = sorted(p.parent.name for p in root.glob("logs/experiments/*/experiment.json"))
    merged: list[str] = []
    seen: set[str] = set()
    for eid in ids + logs_ids:
        if eid not in seen:
            seen.add(eid)
            merged.append(eid)
    return merged


def action_view_experiment() -> int:
    root = repo_root()
    experiment_ids = _list_experiment_ids(root)
    if not experiment_ids:
        print("No experiments found in results/ or logs/experiments/.")
        return 1
    for index, eid in enumerate(experiment_ids, start=1):
        print(f"  {index}. {eid}")
    picked = _pick_index("Experiment", len(experiment_ids))
    if picked is None:
        return 1
    eid = experiment_ids[picked]
    print("  1. describe-experiment")
    print("  2. report-experiment")
    mode = input("View mode [1]: ").strip() or "1"
    if mode == "2":
        return run_subprocess(_resolve_cli("mrf-report") + [eid])
    return run_subprocess(_resolve_cli("mrf-describe-experiment") + [eid])


def action_view_benchmark(status: FrameworkStatus) -> int:
    scenario_id = _pick_scenario(status)
    if scenario_id is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-describe-scenario") + [scenario_id])


def _recent_episode_dirs(root: Path, limit: int = 20) -> list[Path]:
    dirs: list[Path] = []
    for pattern in ("logs/experiments/*/episodes/*", "logs/episodes/*"):
        dirs.extend(p for p in root.glob(pattern) if p.is_dir())
    dirs.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return dirs[:limit]


def action_view_logs() -> int:
    root = repo_root()
    episodes = _recent_episode_dirs(root)
    if not episodes:
        print("No episode logs found under logs/.")
        return 1
    for index, path in enumerate(episodes, start=1):
        rel = path.relative_to(root) if path.is_relative_to(root) else path
        print(f"  {index}. {rel}")
    picked = _pick_index("Episode", len(episodes))
    if picked is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-describe-episode") + [str(episodes[picked])])


def action_play_human(status: FrameworkStatus) -> int:
    scenario_id = _pick_scenario(status)
    if scenario_id is None:
        return 1
    return run_subprocess(
        _resolve_cli("mrf-run") + ["episode", "--strategy", "human", "--scenario", scenario_id]
    )


def action_researcher_guide() -> int:
    root = repo_root()
    candidates = [
        root / "docs" / "architecture.md",
        root / "docs" / "strategies.md",
        root / "README.md",
    ]
    path = next((p for p in candidates if p.is_file()), None)
    if path is None:
        print("No docs found under docs/ or README.md")
        return 1
    print(f"Docs: {path}")
    pager = os.environ.get("PAGER")
    if pager and sys.platform != "win32":
        return run_subprocess([pager, str(path)])
    print(path.read_text(encoding="utf-8"))
    return 0


def action_export_dissertation() -> int:
    from mrf.console.browsers import list_campaign_dirs
    from mrf.report.study_export import export_dissertation_bundle

    campaigns = list_campaign_dirs()
    if not campaigns:
        print("No campaigns in results/.")
        return 1
    for index, path in enumerate(campaigns, start=1):
        print(f"  {index}. {path.name}")
    picked = _pick_index("Campaign to export", len(campaigns))
    if picked is None:
        return 1
    dest = export_dissertation_bundle(campaigns[picked].name)
    print(f"Exported to: {dest}")
    return 0


def action_parity_check(status: FrameworkStatus) -> int:
    scenario_id = _pick_scenario(status)
    if scenario_id is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-benchmark") + ["parity", scenario_id])


def action_verify_repro() -> int:
    root = repo_root()
    manifests = sorted(root.glob("results/repro/*_manifest.json"))
    if not manifests:
        print("No repro manifests under results/repro/.")
        return 1
    for index, path in enumerate(manifests, start=1):
        print(f"  {index}. {path.relative_to(root)}")
    picked = _pick_index("Manifest", len(manifests))
    if picked is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-repro") + ["verify", str(manifests[picked])])


def action_run_campaign_advanced() -> int:
    configs = list_experiment_configs(repo_root())
    if not configs:
        print("No experiment YAML files in experiments/.")
        return 1
    for index, path in enumerate(configs, start=1):
        label = describe_experiment_config_label(path)
        print(f"  {index}. {path.name}{label}")
    picked = _pick_index("Campaign config", len(configs))
    if picked is None:
        return 1
    config = configs[picked]
    cmd = _resolve_cli("mrf-run") + ["campaign", str(config)]
    if input("Dry run only? [y/N]: ").strip().lower() == "y":
        cmd.append("--dry-run")
    elif input("Resume partial run? [y/N]: ").strip().lower() == "y":
        cmd.append("--resume")
    if input("Create publication bundle? [y/N]: ").strip().lower() == "y":
        cmd.append("--publish")
    return run_subprocess(cmd)


def action_analyse_experiment() -> int:
    root = repo_root()
    experiment_ids = _list_experiment_ids(root)
    if not experiment_ids:
        print("No experiments found in results/ or logs/experiments/.")
        return 1
    for index, eid in enumerate(experiment_ids, start=1):
        print(f"  {index}. {eid}")
    picked = _pick_index("Experiment", len(experiment_ids))
    if picked is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-analyse") + ["all", experiment_ids[picked]])


def action_export_results() -> int:
    root = repo_root()
    experiment_ids = _list_experiment_ids(root)
    if not experiment_ids:
        print("No experiments found.")
        return 1
    for index, eid in enumerate(experiment_ids, start=1):
        print(f"  {index}. {eid}")
    picked = _pick_index("Experiment", len(experiment_ids))
    if picked is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-export") + [experiment_ids[picked]])


def action_generate_figures() -> int:
    root = repo_root()
    experiment_ids = _list_experiment_ids(root)
    if not experiment_ids:
        print("No experiments found.")
        return 1
    for index, eid in enumerate(experiment_ids, start=1):
        print(f"  {index}. {eid}")
    picked = _pick_index("Experiment", len(experiment_ids))
    if picked is None:
        return 1
    return run_subprocess(_resolve_cli("mrf-figures") + [experiment_ids[picked]])


def action_benchmark_sweep() -> int:
    root = repo_root()
    default = root / "experiments" / "sweeps" / "benchmark_v1.yaml"
    force = input("Force re-run (delete existing output)? [y/N]: ").strip().lower() == "y"
    cmd = _resolve_cli("mrf-benchmark") + ["sweep", str(default)]
    if force:
        cmd.append("--force")
    return run_subprocess(cmd)


def action_episode_diagnostics() -> int:
    root = repo_root()
    print("Episode diagnostics")
    print("  1. trajectory — knowledge trajectory CSV")
    print("  2. transfer — transfer_diagnostics.json")
    print("  3. policy-agreement — cross-strategy match rates")
    print("  4. strategy-diff — strategy comparison report")
    choice = input("Choice [1-4]: ").strip() or "1"
    episodes = _recent_episode_dirs(root)
    experiment_ids = _list_experiment_ids(root)
    diag = _resolve_cli("mrf-episode-diagnostics")
    if choice == "3":
        if not experiment_ids:
            print("No experiments found.")
            return 1
        for index, eid in enumerate(experiment_ids, start=1):
            print(f"  {index}. {eid}")
        picked = _pick_index("Experiment", len(experiment_ids))
        if picked is None:
            return 1
        return run_subprocess(diag + ["policy-agreement", experiment_ids[picked]])
    if choice == "4":
        if not experiment_ids:
            print("No experiments found.")
            return 1
        for index, eid in enumerate(experiment_ids, start=1):
            print(f"  {index}. {eid}")
        picked = _pick_index("Experiment", len(experiment_ids))
        if picked is None:
            return 1
        out = root / "results" / experiment_ids[picked] / "strategy_diff_console.md"
        return run_subprocess(diag + ["strategy-diff", experiment_ids[picked], "-o", str(out)])
    if not episodes:
        print("No episode logs found.")
        return 1
    for index, path in enumerate(episodes, start=1):
        rel = path.relative_to(root) if path.is_relative_to(root) else path
        print(f"  {index}. {rel}")
    picked = _pick_index("Episode", len(episodes))
    if picked is None:
        return 1
    ep = str(episodes[picked])
    if choice == "2":
        return run_subprocess(diag + ["transfer", ep])
    return run_subprocess(diag + ["trajectory", ep])


def dispatch_choice(choice: str, status: FrameworkStatus) -> int | None:
    """Run a menu action. Returns exit code, or None to continue the menu loop."""
    from mrf.console import browsers

    actions = {
        "1": action_validate_installation,
        "2": lambda: action_validate_benchmarks(status),
        "3": lambda: action_deploy_scenario(status),
        "4": action_run_experiment,
        "5": action_train_rl,
        "6": action_view_experiment,
        "7": browsers.browse_scenarios,
        "8": action_view_logs,
        "9": action_researcher_guide,
        "10": lambda: action_parity_check(status),
        "11": action_verify_repro,
        "12": action_run_campaign_advanced,
        "13": lambda: action_play_human(status),
        "14": action_analyse_experiment,
        "15": action_export_results,
        "16": action_generate_figures,
        "17": action_benchmark_sweep,
        "18": action_episode_diagnostics,
        "19": browsers.browse_campaigns,
        "20": browsers.browse_episodes,
        "21": browsers.browse_strategy_comparison,
        "22": browsers.open_last_research_brief,
        "23": action_export_dissertation,
        "0": None,
    }
    handler = actions.get(choice)
    if handler is None:
        if choice == "0":
            return 0
        print("Unknown option.")
        return None
    return handler()
