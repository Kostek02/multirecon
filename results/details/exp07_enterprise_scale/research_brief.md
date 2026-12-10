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
