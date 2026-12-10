"""Write experiment results INDEX.md for researchers."""

from __future__ import annotations

from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]


def write_experiment_index(experiment_id: str, results_dir: Path | str | None = None) -> Path:
    out = Path(results_dir) if results_dir else _REPO_ROOT / "results" / experiment_id
    out.mkdir(parents=True, exist_ok=True)
    artefacts = sorted(p.name for p in out.iterdir())
    figures = sorted(p.name for p in (out / "figures").iterdir()) if (out / "figures").is_dir() else []
    ep_dir = out / "episodes"
    narratives = sorted(p.name for p in ep_dir.iterdir()) if ep_dir.is_dir() else []

    lines = [
        f"# Experiment index: {experiment_id}",
        "",
        "## Tables and summaries",
        "",
    ]
    for name in artefacts:
        if name != "episodes" and name != "figures":
            lines.append(f"- [{name}]({name})")
    if figures:
        lines.extend(["", "## Figures", ""])
        for fig in figures:
            lines.append(f"- [figures/{fig}](figures/{fig})")
    if narratives:
        lines.extend(["", "## Episode artefacts", ""])
        for ep in narratives:
            lines.append(f"- [episodes/{ep}](episodes/{ep})")
    lines.extend(
        [
            "",
            "## Logs",
            "",
            f"Source of truth: `logs/experiments/{experiment_id}/`",
            "",
        ]
    )
    path = out / "INDEX.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
