# Confirmatory fact pack (`results/report/`)

Cite numbers from **here** and `results/details/<campaign>/`. Do not use raw `results/exp*` staging trees.

| File | Role |
| --- | --- |
| `NUMBERS.md` | Freeze index + completion status |
| `H_VERDICTS.md` | Primary H1/H2/H5/H7/H8/RQ5 |
| `H_SUPPORT.md` | Extent / caveat matrix (hand-curated) |
| `h5_stopping.md` | H5 measurement lock + sac inferential |
| `STATS.md` | Citeable KW/MWU/BH/Cliff excerpts |
| `h4_factorial.md` | EXP04 obs×algo synthesis |
| `h8_parity.md` | Offline sim vs live Docker |
| `NAMING.md` | Display names (encoders, live, protocol) |
| `FIGURES.md` / `REPORT_ASSETS.md` | Curated body figure map |
| `campaigns/<id>.md` | Per-campaign card (brief + descriptive + fig links) |
| `figures/<id>/` | Curated panels only (no dashboard in body) |

Bulk evidence + raw metric dumps stay in `results/details/<id>/` and `results/<id>/figures/`.

## Freeze status

- `exp01_reconnaissance_foundations`: **complete**
- `exp05_constructs_budget_pressure`: **complete**
- `exp05_constructs_false_positives`: **complete**
- `exp05_constructs_sparse_observation`: **complete**
- `exp05_constructs_stopping_voi`: **complete**
- `exp05_constructs_information_dependency`: **complete**
- `exp04_deep_encoder_iv_obs_v1`: **complete**
- `exp04_deep_encoder_iv_obs_v2`: **complete**
- `exp08_sim_baseline_tiny_office`: **complete**
- `exp08_sim_baseline_small_office`: **complete**
- `exp08_sim_to_real_tiny_office`: **complete**
- `exp08_sim_to_real_small_office`: **complete**
- `exp07_enterprise_scale`: **complete**

Re-run: `python -m mrf.report.fact_pack`
