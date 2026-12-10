# Budget pressure

- **campaign.id:** `exp05_constructs_budget_pressure`
- **status:** `complete`
- **details:** `results/details/exp05_constructs_budget_pressure/`

## Research brief

# Research brief — exp05_constructs_budget_pressure

Episodes: **401** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **human** (1.0)
- Fewest steps at full critical: **human** (4.0 steps)
- `no_recon` floor confirmed (critical=0) — H1 discriminability OK

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 4.61 | 0.99 | 0.8625 | 1.8758 | 0.61 | 0.46 | 0.9293 |
| heuristic | 10.17 | 0.83 | 0.6375 | 0.6834 | 6.17 | 0.0 | 5.6265 |
| human | 4.0 | 1.0 | 1.0 | 2.25 | 0.0 | 1.0 | 1.0 |
| no_recon | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| q_learning | 6.28 | 0.95 | 0.8375 | 1.508 | 2.28 | 0.46 | 2.6211 |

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
| dqn | 100 | 0.9900 [0.9700, 1.0000] | 0.9950 | 0.8625 | 1.8758 | 4.6 | 0.9 | 0.4600 |
| heuristic | 100 | 0.8300 [0.7500, 0.9000] | 0.8775 | 0.6375 | 0.6834 | 10.2 | 5.6 | 0.0000 |
| oracle | 1 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 2.2500 | 4.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.9500 [0.9100, 0.9900] | 0.9650 | 0.8375 | 1.5080 | 6.3 | 2.6 | 0.4600 |

## Full artefacts

- Tables: `results/details/exp05_constructs_budget_pressure/tables/`
- Reports: `results/details/exp05_constructs_budget_pressure/reports/`
- Seed metrics: `results/details/exp05_constructs_budget_pressure/seed_metrics.csv`
