# Offline sim small

- **campaign.id:** `exp08_sim_baseline_small_office`
- **status:** `complete`
- **details:** `results/details/exp08_sim_baseline_small_office/`

## Research brief

# Research brief — exp08_sim_baseline_small_office

Episodes: **300** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **dqn** (1.0)
- Fewest steps at full critical: **dqn** (7.64 steps)

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 7.64 | 1.0 | 0.96 | 2.4318 | 1.64 | 1.0 | 1.32 |
| heuristic | 10.99 | 0.98 | 0.985 | 1.719 | 4.99 | 0.96 | 2.3878 |
| q_learning | 18.56 | 0.79 | 0.8125 | 1.5238 | 12.56 | 0.5 | 8.0759 |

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
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.9600 | 2.4318 | 7.6 | 1.3 | 1.0000 |
| heuristic | 100 | 0.9800 [0.9500, 1.0000] | 0.9875 | 0.9850 | 1.7190 | 11.0 | 2.4 | 0.9600 |
| q_learning | 100 | 0.7900 [0.7100, 0.8700] | 0.9587 | 0.8125 | 1.5238 | 18.6 | 8.1 | 0.5000 |

## Full artefacts

- Tables: `results/details/exp08_sim_baseline_small_office/tables/`
- Reports: `results/details/exp08_sim_baseline_small_office/reports/`
- Seed metrics: `results/details/exp08_sim_baseline_small_office/seed_metrics.csv`
