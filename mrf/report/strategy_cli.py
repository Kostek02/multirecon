"""CLI that prints a short strategy summary."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from strategy.heuristic import HEURISTIC_RULES_DOC

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _describe_no_recon() -> str:
    return """# NoRecon

Stops immediately — zero scans.

- Information gain: none by design
- Useful as the lower-bound contrast vs any recon policy
- Same episode logging as other strategies
"""


def _describe_human(scenario_id: str | None = None) -> str:
    from mrf.benchmark.oracle import oracle_actions_for_scenario
    from mrf.config import load_scenario_by_id

    sid = scenario_id or "small_office"
    lines = [
        "# Human strategy",
        "",
        "Batch runs usually inject a scripted oracle path — not a human-subjects study.",
        "Interactive: `mrf-run episode --strategy human`.",
        "",
        f"## Validator oracle (`{sid}`)",
        "",
    ]
    try:
        scenario = load_scenario_by_id(sid)
        for i, action in enumerate(oracle_actions_for_scenario(scenario), 1):
            atype = action.get("type")
            target = action.get("target_subnet") or action.get("target_host") or ""
            lines.append(f"{i}. `{atype}` → {target}")
    except FileNotFoundError:
        lines.append("(scenario not found)")
    lines.append("")
    return "\n".join(lines)


def _describe_q_learning(checkpoint: str | None) -> str:
    from mrf.rl.describe_training import describe_training

    default = _REPO_ROOT / "tests/fixtures/checkpoints/small_office_qlearning.json"
    path = Path(checkpoint) if checkpoint else default
    header = "# Q-Learning strategy\n\nEval-only: greedy Q-table from checkpoint.\n\n"
    return header + describe_training(path)


def describe_strategy(name: str, *, checkpoint: str | None = None, scenario_id: str | None = None) -> str:
    if name == "heuristic":
        return HEURISTIC_RULES_DOC.strip() + "\n\nFull methodology: docs/heuristic_methodology.md"
    if name == "no_recon":
        return _describe_no_recon()
    if name == "human":
        return _describe_human(scenario_id)
    if name == "q_learning":
        return _describe_q_learning(checkpoint)
    raise ValueError(f"unknown strategy: {name!r}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="describe-strategy", description="Print strategy policy summary")
    parser.add_argument("strategy", help="Strategy name: no_recon, heuristic, human, q_learning")
    parser.add_argument("--checkpoint", help="Checkpoint path for q_learning")
    parser.add_argument("--scenario", help="Scenario id for human oracle path")
    args = parser.parse_args(argv)

    try:
        print(describe_strategy(args.strategy, checkpoint=args.checkpoint, scenario_id=args.scenario))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
