# Deep chain (compact encoder)

- **campaign.id:** `exp04_deep_encoder_iv_obs_v1`
- **status:** `complete`
- **details:** `results/details/exp04_deep_encoder_iv_obs_v1/`

## Research brief

# Research brief — exp04_deep_encoder_iv_obs_v1

Episodes: **300** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **heuristic** (0.94)

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 10.33 | 0.0 | 0.64 | 2.8622 | 2.33 | 0.0 | 0.0 |
| heuristic | 16.23 | 0.94 | 0.4715 | 1.9702 | 8.23 | 0.0 | 4.9149 |
| q_learning | 12.16 | 0.53 | 0.66 | 2.9489 | 4.34 | 0.26 | 1.3208 |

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
| dqn | 100 | 0.0000 [0.0000, 0.0000] | 0.6425 | 0.6400 | 2.8622 | 10.3 | 0.0 | 0.0000 |
| heuristic | 100 | 0.9400 [0.8900, 0.9800] | 0.9270 | 0.4715 | 1.9702 | 16.2 | 4.9 | 0.0000 |
| q_learning | 100 | 0.5300 [0.4300, 0.6200] | 0.9060 | 0.6600 | 2.9489 | 12.2 | 1.3 | 0.2600 |

## Full artefacts

- Tables: `results/details/exp04_deep_encoder_iv_obs_v1/tables/`
- Reports: `results/details/exp04_deep_encoder_iv_obs_v1/reports/`
- Seed metrics: `results/details/exp04_deep_encoder_iv_obs_v1/seed_metrics.csv`
