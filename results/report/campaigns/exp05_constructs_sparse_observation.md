# Sparse observation

- **campaign.id:** `exp05_constructs_sparse_observation`
- **status:** `complete`
- **details:** `results/details/exp05_constructs_sparse_observation/`

## Research brief

# Research brief — exp05_constructs_sparse_observation

Episodes: **401** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **heuristic** (1.0)
- Fewest steps at full critical: **heuristic** (11.04 steps)
- `no_recon` floor confirmed (critical=0) — H1 discriminability OK

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 10.27 | 0.95 | 0.665 | 0.738 | 6.27 | 0.0 | 5.6316 |
| heuristic | 11.04 | 1.0 | 0.5925 | 0.6757 | 7.04 | 0.07 | 5.22 |
| human | 2.0 | 0.0 | 0.25 | 1.0 | 0.0 | 0.0 | 0.0 |
| no_recon | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| q_learning | 8.33 | 0.72 | 0.6325 | 1.01 | 4.33 | 0.36 | 2.9722 |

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
| dqn | 100 | 0.9500 [0.9000, 0.9900] | 0.9025 | 0.6650 | 0.7380 | 10.3 | 5.6 | 0.0000 |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.9525 | 0.5925 | 0.6757 | 11.0 | 5.2 | 0.0700 |
| oracle | 1 | 0.0000 [0.0000, 0.0000] | 0.2500 | 0.2500 | 1.0000 | 2.0 | 0.0 | 0.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.7200 [0.6300, 0.8100] | 0.9200 | 0.6325 | 1.0100 | 8.3 | 3.0 | 0.3600 |

## Full artefacts

- Tables: `results/details/exp05_constructs_sparse_observation/tables/`
- Reports: `results/details/exp05_constructs_sparse_observation/reports/`
- Seed metrics: `results/details/exp05_constructs_sparse_observation/seed_metrics.csv`
