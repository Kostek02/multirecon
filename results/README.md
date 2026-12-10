# Results

| Path | Role |
| --- | --- |
| `details/<freeze_id>/` | **Confirmatory research run** — seed metrics, inferential tables, repro manifests, episode logs |
| `report/` | **Claim pack** — `STATS.md`, `NUMBERS.md`, `H_VERDICTS.md`, curated figures |

Local staging trees `results/exp*/` and `logs/` are gitignored and are not part of the published tree.

Cite numbers only from `report/` + `details/`.

Rebuild pack: `python -m mrf.report.fact_pack` · Figures: `python -m mrf.report.thesis_figures`
