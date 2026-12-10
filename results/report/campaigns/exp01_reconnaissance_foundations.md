# Foundations (H1)

- **campaign.id:** `exp01_reconnaissance_foundations`
- **status:** `complete`
- **details:** `results/details/exp01_reconnaissance_foundations/`

## Research brief

# Research brief — exp01_reconnaissance_foundations

Episodes: **300** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **heuristic** (1.0)
- Fewest steps at full critical: **heuristic** (5.66 steps)
- `no_recon` floor confirmed (critical=0) — H1 discriminability OK

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| heuristic | 5.66 | 1.0 | 0.9825 | 1.5925 | 1.66 | 1.0 | 1.0 |
| no_recon | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| q_learning | 20.16 | 0.7 | 0.8125 | 1.2818 | 16.16 | 0.7 | 2.5429 |

## Read next

- [reports/campaign_summary.md](reports/campaign_summary.md) — prose summary
- [reports/oracle_path.md](reports/oracle_path.md) — optimal path
- [reports/strategy_diff.md](reports/strategy_diff.md) — alignment vs oracle
- [reports/stopping_analysis.md](reports/stopping_analysis.md) — stop behaviour
- `episodes/*/episode_story.md` — unified per-episode narrative
- [reports/visual_summary.md](reports/visual_summary.md) — figures index

- `episodes/{strategy}/decision_timeline.md` — per-step decisions

## Notes

Confirmatory freeze protocol: `experiments/protocols/confirmatory_v3_0_0.yaml`.
Offline campaigns: n=100 per learner strategy; live H8: n=30. `human`/`oracle` is n=1 and excluded from pairwise tests. Inferential tables: `tables/tables_inferential.md`; cite pack: `results/report/STATS.md`.

## Descriptive

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.9825 | 0.9825 | 1.5925 | 5.7 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.7000 [0.6100, 0.7900] | 0.8775 | 0.8125 | 1.2818 | 20.2 | 2.5 | 0.7000 |

## Full artefacts

- Tables: `results/details/exp01_reconnaissance_foundations/tables/`
- Reports: `results/details/exp01_reconnaissance_foundations/reports/`
- Seed metrics: `results/details/exp01_reconnaissance_foundations/seed_metrics.csv`
