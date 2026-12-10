"""CLI: describe-heuristic-trace — per-step heuristic rule audit."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from mrf.logging.schema import EVENT_STEP_COMPLETED


def describe_heuristic_trace(episode_dir: Path) -> str:
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
    ]
    manifest = json.loads((episode_dir / "manifest.json").read_text(encoding="utf-8"))
    lines = [
        f"# Heuristic trace: {manifest.get('episode_id')}",
        "",
        "| Step | Action | Rule | Catalogue % | Failed rules |",
        "| ---- | ------ | ---- | ----------- | ------------ |",
    ]
    for event in events:
        if event.get("event_type") != EVENT_STEP_COMPLETED:
            continue
        payload = event.get("payload", {})
        action = payload.get("action", {})
        atype = action.get("type", "?")
        target = action.get("target_subnet") or action.get("target_host") or ""
        trace = payload.get("decision_trace", {})
        preds = trace.get("predicates", {})
        rule = payload.get("heuristic_rule", "—")
        failed = [
            f"{r['rule']}({r['predicate']})"
            for r in trace.get("rule_evaluation_trace", [])
            if not r.get("matched") and r.get("rule") != rule
        ]
        lines.append(
            f"| {event.get('step')} | `{atype}({target})` | {rule} | "
            f"{preds.get('catalogue_completion_pct', '—')} | {', '.join(failed) or '—'} |"
        )
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Heuristic rule trace for one episode")
    parser.add_argument("episode_dir", type=Path)
    parser.add_argument("-o", "--output", type=Path, default=None)
    args = parser.parse_args(argv)
    text = describe_heuristic_trace(args.episode_dir)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
        print(args.output)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
