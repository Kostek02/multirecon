# False positives

- **campaign.id:** `exp05_constructs_false_positives`
- **status:** `complete`
- **details:** `results/details/exp05_constructs_false_positives/`

## Research brief

# Research brief — exp05_constructs_false_positives

Episodes: **401** | Schema: 1.3

> Start here. This page summarises the campaign without reading JSON.

## Top findings

- Highest critical coverage: **heuristic** (1.0)
- Fewest steps at full critical: **human** (4.0 steps)
- `no_recon` floor confirmed (critical=0) — H1 discriminability OK

## Strategy summary

| Strategy | Steps | Critical | Service | Facts/action | Regret | Exploit | Steps after crit. |
| -------- | ----- | -------- | ------- | ------------ | ------ | ------- | ----------------- |
| dqn | 9.0 | 0.95 | 0.754 | 1.2126 | 5.0 | 0.23 | 4.0421 |
| heuristic | 11.81 | 1.0 | 0.528 | 0.8129 | 7.81 | 0.02 | 5.42 |
| human | 4.0 | 1.0 | 0.8 | 2.25 | 0.0 | 1.0 | 1.0 |
| no_recon | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| q_learning | 11.15 | 0.84 | 0.534 | 0.7888 | 7.15 | 0.02 | 6.1667 |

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
| dqn | 100 | 0.9500 [0.9000, 0.9900] | 0.9680 | 0.7540 | 1.2126 | 9.0 | 4.0 | 0.2300 |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.9880 | 0.5280 | 0.8129 | 11.8 | 5.4 | 0.0200 |
| oracle | 1 | 1.0000 [1.0000, 1.0000] | 0.8000 | 0.8000 | 2.2500 | 4.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.8400 [0.7600, 0.9100] | 0.8420 | 0.5340 | 0.7888 | 11.2 | 6.2 | 0.0200 |

## Full artefacts

- Tables: `results/details/exp05_constructs_false_positives/tables/`
- Reports: `results/details/exp05_constructs_false_positives/reports/`
- Seed metrics: `results/details/exp05_constructs_false_positives/seed_metrics.csv`
