# Confirmatory freeze — friendly names

Machine `campaign.id` values stay as written in YAML (outputs and tables key on them).  
Use **Label** in speech and operator docs. Use **Path** in commands.

| Label | campaign.id | Path under `experiments/dissertation/` | Scenario |
| --- | --- | --- | --- |
| Foundations (H1) | `exp01_reconnaissance_foundations` | `EXP01_Reconnaissance_Foundations/campaign.yaml` | `tiny_office` |
| Budget pressure | `exp05_constructs_budget_pressure` | `EXP05_Reconnaissance_Constructs/budget_pressure_v1.yaml` | `budget_pressure_v1` |
| False positives | `exp05_constructs_false_positives` | `EXP05_Reconnaissance_Constructs/false_positives_v1.yaml` | `false_positives_v1` |
| Sparse observation | `exp05_constructs_sparse_observation` | `EXP05_Reconnaissance_Constructs/sparse_observation_v1.yaml` | `sparse_observation_v1` |
| Stopping / VoI | `exp05_constructs_stopping_voi` | `EXP05_Reconnaissance_Constructs/stopping_voi.yaml` | `stopping_voi` |
| IDRF v2 | `exp05_constructs_information_dependency` | `EXP05_Reconnaissance_Constructs/information_dependency_v2.yaml` | `information_dependency_v2` |
| Deep chain (compact encoder) | `exp04_deep_encoder_iv_obs_v1` | `EXP04_Deep_Reinforcement_Learning/deep_chain_v1_obs_v1.yaml` | `deep_chain_v1` + `obs_v1` |
| Deep chain (structured encoder) | `exp04_deep_encoder_iv_obs_v2` | `EXP04_Deep_Reinforcement_Learning/deep_chain_v1_obs_v2.yaml` | `deep_chain_v1` + `obs_v2` |
| Offline sim tiny | `exp08_sim_baseline_tiny_office` | `EXP08_Sim_To_Real/sim_baseline_tiny_office.yaml` | `tiny_office` |
| Offline sim small | `exp08_sim_baseline_small_office` | `EXP08_Sim_To_Real/sim_baseline_small_office.yaml` | `small_office` |
| Live Docker tiny | `exp08_sim_to_real_tiny_office` | `EXP08_Sim_To_Real/tiny_office.yaml` | `tiny_office` |
| Live Docker small | `exp08_sim_to_real_small_office` | `EXP08_Sim_To_Real/small_office.yaml` | `small_office` |
| Enterprise scale | `exp07_enterprise_scale` | `EXP07_Enterprise_Scale/campaign.yaml` | `apex_enterprise_v1` |

Checkpoint naming (lec style): `<scenario>__<strategy>__<encoder>.json`  
See also `CONFIRMATORY_FREEZE.md`.
