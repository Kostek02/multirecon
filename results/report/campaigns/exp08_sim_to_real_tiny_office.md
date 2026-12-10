# Live Docker tiny

- **campaign.id:** `exp08_sim_to_real_tiny_office`
- **status:** `complete`
- **details:** `results/details/exp08_sim_to_real_tiny_office/`

## Research brief

# Research brief — exp08_sim_to_real_tiny_office

Episodes: **90** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **dqn** (1.0)
- Fewest steps at full critical: **heuristic** (6.0 steps)

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 9.0 | 1.0 | 0.75 | 0.8889 | 5.0 | 0.0 | 6.0 |
| heuristic | 6.0 | 1.0 | 1.0 | 1.5 | 2.0 | 1.0 | 2.0 |
| q_learning | 46.0 | 1.0 | 0.75 | 0.1739 | 42.0 | 0.0 | 43.0 |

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
| dqn | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.7500 | 0.8889 | 9.0 | 6.0 | 0.0000 |
| heuristic | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 1.5000 | 6.0 | 2.0 | 1.0000 |
| q_learning | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.7500 | 0.1739 | 46.0 | 43.0 | 0.0000 |

## Full artefacts

- Tables: `results/details/exp08_sim_to_real_tiny_office/tables/`
- Reports: `results/details/exp08_sim_to_real_tiny_office/reports/`
- Seed metrics: `results/details/exp08_sim_to_real_tiny_office/seed_metrics.csv`
