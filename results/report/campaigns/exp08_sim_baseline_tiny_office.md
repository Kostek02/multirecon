# Offline sim tiny

- **campaign.id:** `exp08_sim_baseline_tiny_office`
- **status:** `complete`
- **details:** `results/details/exp08_sim_baseline_tiny_office/`

## Research brief

# Research brief — exp08_sim_baseline_tiny_office

Episodes: **300** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **dqn** (1.0)
- Fewest steps at full critical: **heuristic** (5.66 steps)

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 5.72 | 1.0 | 1.0 | 1.6036 | 1.72 | 1.0 | 2.15 |
| heuristic | 5.66 | 1.0 | 0.9825 | 1.5925 | 1.66 | 1.0 | 1.0 |
| q_learning | 7.12 | 0.98 | 0.9675 | 1.7956 | 3.12 | 0.98 | 2.6633 |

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
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 1.6036 | 5.7 | 2.1 | 1.0000 |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.9825 | 0.9825 | 1.5925 | 5.7 | 1.0 | 1.0000 |
| q_learning | 100 | 0.9800 [0.9500, 1.0000] | 0.9850 | 0.9675 | 1.7956 | 7.1 | 2.7 | 0.9800 |

## Full artefacts

- Tables: `results/details/exp08_sim_baseline_tiny_office/tables/`
- Reports: `results/details/exp08_sim_baseline_tiny_office/reports/`
- Seed metrics: `results/details/exp08_sim_baseline_tiny_office/seed_metrics.csv`
