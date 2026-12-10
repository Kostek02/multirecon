"""Read-only artefact browsers for the research console."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.console.status import repo_root


def _pick_from_list(items: list[str], prompt: str) -> str | None:
    if not items:
        print("Nothing available.")
        return None
    for i, item in enumerate(items, start=1):
        print(f"  {i}. {item}")
    raw = input(f"{prompt} [1-{len(items)}]: ").strip()
    if not raw.isdigit() or int(raw) < 1 or int(raw) > len(items):
        print("Invalid selection.")
        return None
    return items[int(raw) - 1]


def _read_and_pause(path: Path, *, lines: int = 40) -> None:
    if not path.is_file():
        print(f"Not found: {path}")
        return
    content = path.read_text(encoding="utf-8").splitlines()
    for line in content[:lines]:
        print(line)
    if len(content) > lines:
        print(f"\n... ({len(content) - lines} more lines — open {path})")


def list_campaign_dirs(root: Path | None = None) -> list[Path]:
    results = root or repo_root() / "results"
    if not results.is_dir():
        return []
    return sorted(
        p
        for p in results.iterdir()
        if p.is_dir() and ((p / "research_brief.md").is_file() or (p / "INDEX.md").is_file())
    )


def browse_campaigns() -> int:
    campaigns = list_campaign_dirs()
    if not campaigns:
        print("No campaigns in results/. Run: mrf-run campaign <yaml>")
        return 0
    picked = _pick_from_list([p.name for p in campaigns], "Campaign")
    if not picked:
        return 0
    camp = repo_root() / "results" / picked
    print(f"\n=== {picked} ===\n")
    for name in ("research_brief.md", "INDEX.md", "README.md"):
        path = camp / name
        if path.is_file():
            print(f"--- {name} ---")
            _read_and_pause(path, lines=50)
            print()
    return 0


def browse_scenarios() -> int:
    from mrf.console.status import list_scenario_ids

    ids = list_scenario_ids(repo_root())
    picked = _pick_from_list(ids, "Scenario")
    if not picked:
        return 0
    gen = repo_root() / "docs" / "generated" / "scenarios" / f"{picked}.md"
    if gen.is_file():
        _read_and_pause(gen, lines=60)
    else:
        print(f"Run: describe-scenario {picked}")
    oracle = repo_root() / "docs" / "generated" / "scenarios" / f"{picked}_oracle.md"
    if oracle.is_file():
        print(f"\n--- oracle path ---")
        _read_and_pause(oracle, lines=30)
    return 0


def browse_episodes() -> int:
    campaigns = list_campaign_dirs()
    picked = _pick_from_list([p.name for p in campaigns], "Campaign")
    if not picked:
        return 0
    eps_root = repo_root() / "results" / picked / "episodes"
    if not eps_root.is_dir():
        print("No episodes/ in campaign.")
        return 0
    episodes = sorted(p.name for p in eps_root.iterdir() if p.is_dir())
    ep_name = _pick_from_list(episodes, "Episode folder")
    if not ep_name:
        return 0
    ep_dir = eps_root / ep_name
    for sub in sorted(ep_dir.iterdir()):
        if sub.is_dir():
            inner = sorted(p.name for p in sub.iterdir() if p.is_dir())
            if inner:
                ep_name2 = _pick_from_list(inner, f"Episode in {sub.name}")
                if ep_name2:
                    ep_dir = sub / ep_name2
                break
    story = ep_dir / "episode_story.md"
    if story.is_file():
        _read_and_pause(story, lines=80)
    else:
        expl = ep_dir / "episode_explanation.md"
        if expl.is_file():
            _read_and_pause(expl, lines=60)
        else:
            print(f"No story at {ep_dir}")
    return 0


def browse_oracle() -> int:
    from mrf.console.status import list_scenario_ids

    ids = list_scenario_ids(repo_root())
    picked = _pick_from_list(ids, "Scenario")
    if not picked:
        return 0
    path = repo_root() / "docs" / "generated" / "scenarios" / f"{picked}_oracle.md"
    if path.is_file():
        _read_and_pause(path, lines=80)
    else:
        print(f"Run: describe-oracle {picked}")
    return 0


def browse_strategy_comparison() -> int:
    campaigns = [p for p in list_campaign_dirs() if (p / "campaign_summary.json").is_file()]
    if not campaigns:
        print("No multi-strategy campaigns found.")
        return 0
    picked = _pick_from_list([p.name for p in campaigns], "Campaign")
    if not picked:
        return 0
    camp = repo_root() / "results" / picked
    comp = camp / "reports" / "strategy_comparison.md"
    if comp.is_file():
        _read_and_pause(comp, lines=60)
    summary = camp / "campaign_summary.json"
    if summary.is_file():
        data = json.loads(summary.read_text(encoding="utf-8"))
        print("\n--- strategy means ---")
        for name, strat in sorted((data.get("strategies") or {}).items()):
            crit = strat.get("coverage", {}).get("critical_mean", "—")
            steps = strat.get("cost", {}).get("step_count_mean", "—")
            print(f"  {name}: critical={crit}, steps={steps}")
    return 0


def open_last_research_brief() -> int:
    last = repo_root() / "results" / ".last_campaign.json"
    if last.is_file():
        data = json.loads(last.read_text(encoding="utf-8"))
        cid = data.get("campaign_id")
        if cid:
            brief = repo_root() / "results" / cid / "research_brief.md"
            if brief.is_file():
                _read_and_pause(brief, lines=60)
                return 0
    campaigns = list_campaign_dirs()
    if campaigns:
        brief = campaigns[-1] / "research_brief.md"
        if brief.is_file():
            _read_and_pause(brief, lines=60)
            return 0
    print("No research brief found. Run a campaign first.")
    return 0
