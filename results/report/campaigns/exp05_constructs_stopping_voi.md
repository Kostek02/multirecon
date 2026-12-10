# Stopping / VoI

- **campaign.id:** `exp05_constructs_stopping_voi`
- **status:** `complete`
- **details:** `results/details/exp05_constructs_stopping_voi/`

## Research brief

# Research brief — exp05_constructs_stopping_voi

Episodes: **401** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **dqn** (1.0)
- Fewest steps at full critical: **human** (4.0 steps)
- `no_recon` floor confirmed (critical=0) — H1 discriminability OK

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 6.85 | 1.0 | 0.812 | 1.5348 | 2.85 | 0.3 | 2.71 |
| heuristic | 11.3 | 1.0 | 0.67 | 0.736 | 7.3 | 0.5 | 6.72 |
| human | 4.0 | 1.0 | 0.8 | 2.25 | 0.0 | 1.0 | 1.0 |
| no_recon | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| q_learning | 9.15 | 0.94 | 0.866 | 1.1512 | 5.15 | 0.82 | 5.4468 |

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
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 0.9960 | 0.8120 | 1.5348 | 6.8 | 2.7 | 0.3000 |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.7860 | 0.6700 | 0.7360 | 11.3 | 6.7 | 0.5000 |
| oracle | 1 | 1.0000 [1.0000, 1.0000] | 0.8000 | 0.8000 | 2.2500 | 4.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.9400 [0.8900, 0.9800] | 0.9060 | 0.8660 | 1.1512 | 9.2 | 5.4 | 0.8200 |

## Full artefacts

- Tables: `results/details/exp05_constructs_stopping_voi/tables/`
- Reports: `results/details/exp05_constructs_stopping_voi/reports/`
- Seed metrics: `results/details/exp05_constructs_stopping_voi/seed_metrics.csv`
