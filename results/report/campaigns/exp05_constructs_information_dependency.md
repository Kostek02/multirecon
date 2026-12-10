# IDRF v2

- **campaign.id:** `exp05_constructs_information_dependency`
- **status:** `complete`
- **details:** `results/details/exp05_constructs_information_dependency/`

## Research brief

# Research brief — exp05_constructs_information_dependency

Episodes: **401** | Schema: 2.0

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **dqn** (1.0)
- Fewest steps at full critical: **human** (6.0 steps)
- `no_recon` floor confirmed (critical=0) — H1 discriminability OK

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 9.13 | 1.0 | 0.9769 | 3.9785 | 3.13 | 1.0 | 2.8 |
| heuristic | 14.84 | 0.91 | 0.8244 | 2.3434 | 8.84 | 0.38 | 5.011 |
| human | 6.0 | 1.0 | 0.9375 | 5.5 | 0.0 | 1.0 | 1.0 |
| no_recon | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| q_learning | 21.88 | 0.3 | 0.5794 | 1.1523 | 15.91 | 0.0 | 11.6333 |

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
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.9769 | 3.9785 | 9.1 | 2.8 | 1.0000 |
| heuristic | 100 | 0.9100 [0.8500, 0.9600] | 0.9700 | 0.8244 | 2.3434 | 14.8 | 5.0 | 0.3800 |
| oracle | 1 | 1.0000 [1.0000, 1.0000] | 0.9375 | 0.9375 | 5.5000 | 6.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.3000 [0.2100, 0.3900] | 0.7575 | 0.5794 | 1.1523 | 21.9 | 11.6 | 0.0000 |

## Full artefacts

- Tables: `results/details/exp05_constructs_information_dependency/tables/`
- Reports: `results/details/exp05_constructs_information_dependency/reports/`
- Seed metrics: `results/details/exp05_constructs_information_dependency/seed_metrics.csv`
