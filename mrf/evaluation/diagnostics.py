"""Research diagnostics — transfer RCA, trajectories, policy agreement."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any

from envs.action import Action, ActionType
from mrf.logging.paths import experiment_dir
from mrf.logging.schema import EVENT_EPISODE_FINISHED, EVENT_STEP_COMPLETED
from mrf.rl.encoding import action_key, state_key

_REPO_ROOT = Path(__file__).resolve().parents[2]


def load_episode_events(episode_dir: Path | str) -> list[dict[str, Any]]:
    path = Path(episode_dir) / "events.jsonl"
    if not path.is_file():
        raise FileNotFoundError(f"events.jsonl not found: {path}")
    return [json.loads(line) for line in path.read_text(encoding="utf-8").strip().splitlines()]


def load_replay(episode_dir: Path | str) -> dict[str, Any]:
    path = Path(episode_dir) / "replay.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _step_actions(events: list[dict[str, Any]]) -> list[dict[str, Any] | None]:
    steps = [
        e
        for e in events
        if e.get("event_type") == EVENT_STEP_COMPLETED
    ]
    return [s.get("payload", {}).get("action") for s in steps]


def _action_signature(action: dict[str, Any] | None) -> str:
    if action is None:
        return "?"
    return repr((action.get("type"), action.get("target_subnet"), action.get("target_host")))


def compare_episode_replays(
    episode_a: Path | str,
    episode_b: Path | str,
) -> dict[str, Any]:
    """Step-level action divergence between two episodes."""
    actions_a = _step_actions(load_episode_events(episode_a))
    actions_b = _step_actions(load_episode_events(episode_b))
    max_len = max(len(actions_a), len(actions_b), 1)
    divergences: list[dict[str, Any]] = []
    first_divergence: int | None = None
    matches = 0
    for i in range(max(len(actions_a), len(actions_b))):
        sig_a = _action_signature(actions_a[i] if i < len(actions_a) else None)
        sig_b = _action_signature(actions_b[i] if i < len(actions_b) else None)
        if sig_a == sig_b:
            matches += 1
        else:
            if first_divergence is None:
                first_divergence = i + 1
            divergences.append(
                {
                    "step": i + 1,
                    "a": actions_a[i] if i < len(actions_a) else None,
                    "b": actions_b[i] if i < len(actions_b) else None,
                }
            )
    return {
        "steps_a": len(actions_a),
        "steps_b": len(actions_b),
        "matching_prefix_steps": matches if not divergences else first_divergence - 1 if first_divergence else 0,
        "first_divergence_step": first_divergence,
        "divergences": divergences,
        "action_match_rate": round(matches / max_len, 4),
    }


def build_transfer_diagnostics(
    episode_dir: Path | str,
    *,
    checkpoint_path: Path | str | None = None,
    oracle_actions: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Per-episode transfer diagnostic bundle."""
    episode_dir = Path(episode_dir)
    events = load_episode_events(episode_dir)
    manifest = json.loads((episode_dir / "manifest.json").read_text(encoding="utf-8"))
    steps = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]

    state_keys: list[str] = []
    unseen_states = 0
    q_margins: list[float | None] = []
    phantom_total = 0
    frontier_sizes: list[int] = []

    q_table_states: set[str] = set()
    if checkpoint_path:
        ckpt = json.loads(Path(checkpoint_path).read_text(encoding="utf-8"))
        q_table_states = set((ckpt.get("q_table") or ckpt.get("values", {})).keys())

    for step_event in steps:
        payload = step_event.get("payload", {})
        obs = payload.get("observation_vector") or payload.get("observation")
        if obs is not None:
            sk = state_key(obs)
            state_keys.append(sk)
            if checkpoint_path and sk not in q_table_states:
                unseen_states += 1
        else:
            ql_ctx = payload.get("q_learning_context", {})
            if ql_ctx.get("state_key"):
                state_keys.append(ql_ctx["state_key"])
                if checkpoint_path and ql_ctx["state_key"] not in q_table_states:
                    unseen_states += 1

        ql_ctx = payload.get("q_learning_context", {})
        q_margins.append(ql_ctx.get("margin"))

        kd = payload.get("knowledge_delta", {})
        phantom_total += int(kd.get("phantom_hosts_filtered", 0))

        dc = payload.get("decision_context", {})
        frontier_sizes.append(int(dc.get("valid_action_count", 0)))

    finished = next(
        (e for e in events if e.get("event_type") == EVENT_EPISODE_FINISHED),
        None,
    )
    finished_payload = finished.get("payload", {}) if finished else {}

    oracle_divergence: dict[str, Any] | None = None
    if oracle_actions:
        episode_actions = [s.get("payload", {}).get("action") for s in steps]
        for i, (ep_act, or_act) in enumerate(zip(episode_actions, oracle_actions)):
            if _action_signature(ep_act) != _action_signature(or_act):
                oracle_divergence = {"step": i + 1, "episode": ep_act, "oracle": or_act}
                break
        if oracle_divergence is None and len(episode_actions) != len(oracle_actions):
            oracle_divergence = {
                "step": min(len(episode_actions), len(oracle_actions)) + 1,
                "episode": None,
                "oracle": None,
                "length_mismatch": True,
            }

    scan_hashes: list[str] = []
    scans_dir = episode_dir / "scans"
    if scans_dir.is_dir():
        for xml in sorted(scans_dir.glob("*.xml")):
            digest = hashlib.sha256(xml.read_bytes()).hexdigest()[:16]
            scan_hashes.append(f"{xml.name}:{digest}")

    return {
        "episode_id": manifest.get("episode_id"),
        "strategy": manifest.get("strategy"),
        "backend_mode": manifest.get("backend_mode"),
        "scenario_id": manifest.get("scenario_id"),
        "state_key_sequence": state_keys,
        "unseen_state_steps": unseen_states,
        "unique_state_keys": len(set(state_keys)),
        "q_margin_per_step": q_margins,
        "phantom_hosts_filtered_total": phantom_total,
        "frontier_size_per_step": frontier_sizes,
        "step_count": finished_payload.get("step_count", len(steps)),
        "final_coverage": finished_payload.get("final_coverage"),
        "discovered_host_ids": finished_payload.get("discovered_host_ids"),
        "redundant_action_count": finished_payload.get("redundant_action_count"),
        "first_oracle_divergence": oracle_divergence,
        "scan_xml_hashes": scan_hashes,
    }


def export_knowledge_trajectory(
    episode_dir: Path | str,
    output_path: Path | str | None = None,
) -> Path:
    """Write CSV time series of coverage and knowledge growth."""
    episode_dir = Path(episode_dir)
    events = load_episode_events(episode_dir)
    steps = [e for e in events if e.get("event_type") == EVENT_STEP_COMPLETED]

    out = Path(output_path) if output_path else episode_dir / "trajectory.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "step",
        "action_type",
        "target_subnet",
        "target_host",
        "host_count",
        "service_count",
        "reachable_subnets",
        "critical_coverage",
        "service_coverage",
        "facts_gained",
        "frontier_size",
        "redundant",
        "phantom_filtered",
        "heuristic_rule",
        "q_margin",
        "decision_strategy",
    ]
    with out.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for step_event in steps:
            payload = step_event.get("payload", {})
            action = payload.get("action") or {}
            cum = payload.get("cumulative", {})
            cov = payload.get("coverage", {})
            outcome = payload.get("step_outcome", {})
            kd = payload.get("knowledge_delta", {})
            dc = payload.get("decision_context", {})
            trace = payload.get("decision_trace", {})
            ql = payload.get("q_learning_context", {})
            writer.writerow(
                {
                    "step": step_event.get("step"),
                    "action_type": action.get("type"),
                    "target_subnet": action.get("target_subnet"),
                    "target_host": action.get("target_host"),
                    "host_count": cum.get("host_count"),
                    "service_count": cum.get("service_count"),
                    "reachable_subnets": cum.get("reachable_subnet_count"),
                    "critical_coverage": cov.get("critical"),
                    "service_coverage": cov.get("service"),
                    "facts_gained": outcome.get("facts_gained"),
                    "frontier_size": dc.get("valid_action_count"),
                    "redundant": payload.get("redundant"),
                    "phantom_filtered": kd.get("phantom_hosts_filtered", 0),
                    "heuristic_rule": payload.get("heuristic_rule") or trace.get("rule"),
                    "q_margin": ql.get("margin"),
                    "decision_strategy": trace.get("strategy"),
                }
            )
    return out


def policy_agreement_matrix(
    episode_dirs: dict[str, Path | str],
) -> dict[str, Any]:
    """Pairwise action-prefix match rates across strategies (same seed/backend assumed)."""
    replays: dict[str, list[str]] = {}
    for strategy, ep_dir in episode_dirs.items():
        actions = _step_actions(load_episode_events(ep_dir))
        replays[strategy] = [_action_signature(a) for a in actions]

    strategies = sorted(replays.keys())
    matrix: dict[str, dict[str, float]] = {}
    for a in strategies:
        matrix[a] = {}
        for b in strategies:
            acts_a = replays[a]
            acts_b = replays[b]
            common = min(len(acts_a), len(acts_b))
            if common == 0:
                matrix[a][b] = 0.0
                continue
            matches = sum(1 for i in range(common) if acts_a[i] == acts_b[i])
            matrix[a][b] = round(matches / max(len(acts_a), len(acts_b)), 4)
    return {"strategies": strategies, "action_match_rate": matrix}


def analyze_state_collisions(checkpoint_path: Path | str) -> dict[str, Any]:
    """Q-table state space summary for transfer robustness."""
    ckpt = json.loads(Path(checkpoint_path).read_text(encoding="utf-8"))
    values = ckpt.get("q_table") or ckpt.get("values", {})
    state_count = len(values)
    action_counts = [len(actions) for actions in values.values()]
    return {
        "checkpoint_path": str(checkpoint_path),
        "state_count": state_count,
        "total_state_action_pairs": sum(action_counts),
        "mean_actions_per_state": round(sum(action_counts) / state_count, 2) if state_count else 0,
        "max_actions_per_state": max(action_counts) if action_counts else 0,
    }


def write_transfer_diagnostics(
    episode_dir: Path | str,
    output_path: Path | str | None = None,
    **kwargs: Any,
) -> Path:
    episode_dir = Path(episode_dir)
    out = Path(output_path) if output_path else episode_dir / "transfer_diagnostics.json"
    payload = build_transfer_diagnostics(episode_dir, **kwargs)
    out.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return out


def generate_transfer_rca_markdown(
    *,
    experiment_id: str,
    offline_summary_path: Path | str,
    live_summary_path: Path | str,
    offline_episode_dirs: dict[str, Path | str] | None = None,
    live_episode_dirs: dict[str, Path | str] | None = None,
    checkpoint_path: Path | str | None = None,
    oracle_actions: list[dict[str, Any]] | None = None,
) -> str:
    """Build RCA report from summaries and optional episode diagnostics."""
    offline = json.loads(Path(offline_summary_path).read_text(encoding="utf-8"))
    live = json.loads(Path(live_summary_path).read_text(encoding="utf-8"))

    lines = [
        f"# Transfer RCA — {experiment_id}",
        "",
        "## Summary comparison",
        "",
        "| Strategy | Backend | Critical | Steps | Service cov | Redundancy | Success |",
        "| -------- | ------- | -------- | ----- | ----------- | ---------- | ------- |",
    ]

    for label, summary, backend in (
        ("offline", offline, "offline_fixture"),
        ("live", live, "live"),
    ):
        for strategy, data in sorted(summary.get("strategies", {}).items()):
            cov = data.get("coverage", {})
            cost = data.get("cost", {})
            red = data.get("redundancy", {})
            util = data.get("downstream_utility", {})
            lines.append(
                f"| {strategy} | {backend} | {cov.get('critical_mean')} | "
                f"{cost.get('step_count_mean')} | {cov.get('service_mean')} | "
                f"{red.get('redundancy_rate_mean')} | {util.get('success_rate')} |"
            )

    lines.extend(["", "## Classification", ""])

    ql_live = live.get("strategies", {}).get("q_learning", {})
    ql_off = offline.get("strategies", {}).get("q_learning", {})
    heur_live = live.get("strategies", {}).get("heuristic", {})

    if ql_live.get("coverage", {}).get("critical_mean", 1) == 0.0:
        lines.append(
            "- **Q-Learning:** `critical_coverage` transfer **failed** — policy did not discover db01 live."
        )
        lines.append(
            "- **Primary mechanism (hypothesis):** `state_aliasing` — coarse observation vector maps live "
            "knowledge states to unseen or suboptimal Q-table keys; greedy defaults (Q=0) select redundant scans."
        )
    if heur_live.get("coverage", {}).get("critical_mean") == 1.0:
        lines.append(
            "- **Heuristic:** partial transfer — critical asset found live but path degraded "
            f"({heur_live.get('cost', {}).get('step_count_mean')} steps vs "
            f"{ql_off.get('cost', {}).get('step_count_mean')} offline Q-L baseline)."
        )
        lines.append(
            "- **Contributing factors:** `phantom_host_filtering`, sparse live scan ranges, "
            "heuristic R1 catalogue stopping under incomplete service coverage."
        )

    lines.extend(["", "## Episode diagnostics", ""])

    if offline_episode_dirs and live_episode_dirs:
        for strategy in sorted(set(offline_episode_dirs) & set(live_episode_dirs)):
            cmp_result = compare_episode_replays(
                offline_episode_dirs[strategy],
                live_episode_dirs[strategy],
            )
            lines.append(f"### {strategy}")
            lines.append(f"- First divergence step: {cmp_result.get('first_divergence_step')}")
            lines.append(f"- Action match rate: {cmp_result.get('action_match_rate')}")
            for d in cmp_result.get("divergences", [])[:5]:
                lines.append(f"- Step {d['step']}: offline={d['a']} live={d['b']}")
            lines.append("")

    if checkpoint_path:
        collision = analyze_state_collisions(checkpoint_path)
        lines.extend(
            [
                "## Q-table state space",
                "",
                f"- States in checkpoint: {collision['state_count']}",
                f"- Mean actions per state: {collision['mean_actions_per_state']}",
                "",
            ]
        )

    if live_episode_dirs and "q_learning" in live_episode_dirs:
        diag = build_transfer_diagnostics(
            live_episode_dirs["q_learning"],
            checkpoint_path=checkpoint_path,
            oracle_actions=oracle_actions,
        )
        lines.extend(
            [
                "## Q-Learning live episode",
                "",
                f"- Unseen state steps: {diag.get('unseen_state_steps')}",
                f"- Unique state keys: {diag.get('unique_state_keys')}",
                f"- Phantom hosts filtered: {diag.get('phantom_hosts_filtered_total')}",
                f"- Redundant actions: {diag.get('redundant_action_count')}",
                f"- First oracle divergence: {diag.get('first_oracle_divergence')}",
                "",
            ]
        )

    lines.extend(
        [
            "## Scoped sim-to-real claim (protocol v1.0.1)",
            "",
            "- Heuristic may claim **critical discovery** maintenance live (with efficiency caveat).",
            "- Q-L may **not** claim transfer; report as negative evidence for fixture-trained tabular policies.",
            "- Do not retrain checkpoint to reverse outcome without protocol amendment.",
            "",
        ]
    )
    return "\n".join(lines)


def oracle_actions_from_experiment_yaml(yaml_path: Path | str) -> list[dict[str, Any]]:
    """Extract human oracle scripted actions from experiment YAML."""
    import yaml

    raw = yaml.safe_load(Path(yaml_path).read_text(encoding="utf-8"))
    for run in raw.get("experiment", {}).get("runs", []):
        if run.get("strategy") == "human" and run.get("scripted"):
            return run["scripted"][0]["actions"]
    return []


def compare_step_alignment(
    baseline_episode: Path | str,
    target_episode: Path | str,
) -> str:
    """Markdown step-by-step alignment table between two episodes."""
    base_events = load_episode_events(baseline_episode)
    target_events = load_episode_events(target_episode)
    base_steps = [e for e in base_events if e.get("event_type") == EVENT_STEP_COMPLETED]
    target_steps = [e for e in target_events if e.get("event_type") == EVENT_STEP_COMPLETED]
    base_manifest = json.loads((Path(baseline_episode) / "manifest.json").read_text(encoding="utf-8"))
    target_manifest = json.loads((Path(target_episode) / "manifest.json").read_text(encoding="utf-8"))

    lines = [
        "# Step alignment",
        "",
        f"- **Baseline:** {base_manifest.get('strategy')} ({base_manifest.get('episode_id')})",
        f"- **Compare:** {target_manifest.get('strategy')} ({target_manifest.get('episode_id')})",
        "",
        "| Step | Baseline action | Compare action | Match | Critical (compare) |",
        "| ---- | --------------- | -------------- | ----- | ------------------ |",
    ]
    max_len = max(len(base_steps), len(target_steps))
    for i in range(max_len):
        b = base_steps[i].get("payload", {}) if i < len(base_steps) else {}
        t = target_steps[i].get("payload", {}) if i < len(target_steps) else {}
        ba = _action_signature(b.get("action"))
        ta = _action_signature(t.get("action"))
        crit = t.get("coverage", {}).get("critical", 0)
        match = "yes" if ba == ta else "**no**"
        lines.append(f"| {i + 1} | `{ba}` | `{ta}` | {match} | {crit:.2f} |")
    cmp = compare_episode_replays(baseline_episode, target_episode)
    lines.extend(
        [
            "",
            f"First divergence at step {cmp.get('first_divergence_step', '—')}.",
            f"Action match rate: {cmp.get('action_match_rate')}.",
            "",
        ]
    )
    return "\n".join(lines)


def generate_strategy_diff_markdown(experiment_id: str) -> str:
    """Aligned strategy comparison for one experiment (oracle baseline if present)."""
    root = experiment_dir(experiment_id) / "episodes"
    by_strategy: dict[str, Path] = {}
    for ep in sorted(p for p in root.iterdir() if p.is_dir()):
        manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
        strat = manifest.get("strategy")
        if strat and strat not in by_strategy:
            by_strategy[strat] = ep

    baseline = by_strategy.get("human") or by_strategy.get("heuristic")
    if baseline is None and by_strategy:
        baseline = next(iter(by_strategy.values()))

    lines = [
        f"# Strategy diff — {experiment_id}",
        "",
    ]
    if baseline is None:
        return lines[0] + "\n\nNo episodes found.\n"

    base_manifest = json.loads((baseline / "manifest.json").read_text(encoding="utf-8"))
    lines.append(f"Baseline episode: **{base_manifest.get('strategy')}** (`{base_manifest.get('episode_id')}`)")
    lines.append("")

    for strat, ep in sorted(by_strategy.items()):
        if ep == baseline:
            continue
        lines.append(compare_step_alignment(baseline, ep))
        lines.append("")

    return "\n".join(lines)

