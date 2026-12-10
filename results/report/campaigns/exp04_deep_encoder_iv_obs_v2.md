# Deep chain (structured encoder)

- **campaign.id:** `exp04_deep_encoder_iv_obs_v2`
- **status:** `complete`
- **details:** `results/details/exp04_deep_encoder_iv_obs_v2/`

## Research brief

# Research brief — exp04_deep_encoder_iv_obs_v2

Episodes: **300** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **heuristic** (0.94)

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 11.24 | 0.71 | 0.849 | 3.5342 | 3.24 | 0.36 | 0.4648 |
| heuristic | 16.23 | 0.94 | 0.4715 | 1.9702 | 8.23 | 0.0 | 4.9149 |
| q_learning | 23.53 | 0.0 | 0.2165 | 0.4582 | 15.53 | 0.0 | 0.0 |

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
| dqn | 100 | 0.7100 [0.6200, 0.7900] | 0.9380 | 0.8490 | 3.5342 | 11.2 | 0.5 | 0.3600 |
| heuristic | 100 | 0.9400 [0.8900, 0.9800] | 0.9270 | 0.4715 | 1.9702 | 16.2 | 4.9 | 0.0000 |
| q_learning | 100 | 0.0000 [0.0000, 0.0000] | 0.3000 | 0.2165 | 0.4582 | 23.5 | 0.0 | 0.0000 |

## Full artefacts

- Tables: `results/details/exp04_deep_encoder_iv_obs_v2/tables/`
- Reports: `results/details/exp04_deep_encoder_iv_obs_v2/reports/`
- Seed metrics: `results/details/exp04_deep_encoder_iv_obs_v2/seed_metrics.csv`
