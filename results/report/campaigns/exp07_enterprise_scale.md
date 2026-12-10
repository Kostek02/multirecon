# Enterprise scale

- **campaign.id:** `exp07_enterprise_scale`
- **status:** `complete`
- **details:** `results/details/exp07_enterprise_scale/`

## Research brief

# Research brief — exp07_enterprise_scale

Episodes: **401** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **human** (0.75)
- `no_recon` floor confirmed (critical=0) — H1 discriminability OK

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 17.94 | 0.7175 | 1.0 | 3.9308 | 7.94 | 1.0 | 0.0 |
| heuristic | 23.73 | 0.72 | 1.0 | 2.6914 | 13.73 | 0.99 | 0.0 |
| human | 10.0 | 0.75 | 1.0 | 6.8 | 0.0 | 1.0 | 0.0 |
| no_recon | 1.0 | 0.0 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| q_learning | 43.0 | 0.0 | 1.0 | 0.2563 | 33.0 | 0.0 | 0.0 |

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
| dqn | 100 | 0.7175 [0.7000, 0.7325] | 0.6852 | 1.0000 | 3.9308 | 17.9 | 0.0 | 1.0000 |
| heuristic | 100 | 0.7200 [0.6950, 0.7400] | 0.6310 | 1.0000 | 2.6914 | 23.7 | 0.0 | 0.9900 |
| oracle | 1 | 0.7500 [0.7500, 0.7500] | 0.6458 | 1.0000 | 6.8000 | 10.0 | 0.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.0000 [0.0000, 0.0000] | 0.1250 | 1.0000 | 0.2563 | 43.0 | 0.0 | 0.0000 |

## Full artefacts

- Tables: `results/details/exp07_enterprise_scale/tables/`
- Reports: `results/details/exp07_enterprise_scale/reports/`
- Seed metrics: `results/details/exp07_enterprise_scale/seed_metrics.csv`
