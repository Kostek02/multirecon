# Experiment report: `exp08_sim_to_real_tiny_office`
## Overview
- Scenario: `tiny_office`
- Backend: `live`
- Episodes: 90
- Config SHA256: `5acab558eb8d2f9c8c3e2c44975422e2cff2b72bb11dae524425251cf69f531f`
- Git commit: `02cc159`
- MRF version: `1.0.0`

## Strategies
- **dqn**: 30 runs
- **heuristic**: 30 runs
- **q_learning**: 30 runs

## Descriptive statistics

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 30 | 1.0000 | 1.0000 | 0.7500 | 0.8889 | 9.0 | 6.0 | 0.0000 |
| heuristic | 30 | 1.0000 | 1.0000 | 1.0000 | 1.5000 | 6.0 | 2.0 | 1.0000 |
| q_learning | 30 | 1.0000 | 1.0000 | 0.7500 | 0.1739 | 46.0 | 43.0 | 0.0000 |

## Inferential statistics

### belief_entropy_at_stop

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### budget_utilisation

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### critical_coverage

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### exploitation_success

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### facts_per_action

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### host_coverage

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### info_gain_per_cost

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### information_unlocks_fired

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### knowledge_objects_revealed

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### marginal_value_post_critical

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### marginal_voi_at_stop

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### mission_sufficiency_rate

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### policy_divergence_rate

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### regret_vs_oracle_steps

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### service_coverage

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### step_count

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### steps_after_critical

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### steps_after_sufficiency

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### total_info_gain

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### unlock_efficiency

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### unlock_latency

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |


## Episode index

| Episode | Strategy | Seed |
| --- | --- | ---: |
| ep_20261209T153049_heuristic_s1 | heuristic | 1 |
| ep_20261209T153121_heuristic_s2 | heuristic | 2 |
| ep_20261209T153153_heuristic_s3 | heuristic | 3 |
| ep_20261209T153225_heuristic_s4 | heuristic | 4 |
| ep_20261209T153258_heuristic_s5 | heuristic | 5 |
| ep_20261209T153330_heuristic_s6 | heuristic | 6 |
| ep_20261209T153402_heuristic_s7 | heuristic | 7 |
| ep_20261209T153434_heuristic_s8 | heuristic | 8 |
| ep_20261209T153506_heuristic_s9 | heuristic | 9 |
| ep_20261209T153538_heuristic_s10 | heuristic | 10 |
| ep_20261209T153611_heuristic_s11 | heuristic | 11 |
| ep_20261209T153645_heuristic_s12 | heuristic | 12 |
| ep_20261209T153717_heuristic_s13 | heuristic | 13 |
| ep_20261209T153751_heuristic_s14 | heuristic | 14 |
| ep_20261209T153824_heuristic_s15 | heuristic | 15 |
| ep_20261209T153857_heuristic_s16 | heuristic | 16 |
| ep_20261209T153930_heuristic_s17 | heuristic | 17 |
| ep_20261209T154003_heuristic_s18 | heuristic | 18 |
| ep_20261209T154036_heuristic_s19 | heuristic | 19 |
| ep_20261209T154109_heuristic_s20 | heuristic | 20 |
| ep_20261209T154141_heuristic_s21 | heuristic | 21 |
| ep_20261209T154214_heuristic_s22 | heuristic | 22 |
| ep_20261209T154246_heuristic_s23 | heuristic | 23 |
| ep_20261209T154319_heuristic_s24 | heuristic | 24 |
| ep_20261209T154352_heuristic_s25 | heuristic | 25 |
| ep_20261209T154425_heuristic_s26 | heuristic | 26 |
| ep_20261209T154457_heuristic_s27 | heuristic | 27 |
| ep_20261209T154529_heuristic_s28 | heuristic | 28 |
| ep_20261209T154602_heuristic_s29 | heuristic | 29 |
| ep_20261209T154635_heuristic_s30 | heuristic | 30 |
| ep_20261209T154708_q_learning_s1 | q_learning | 1 |
| ep_20261209T155132_q_learning_s2 | q_learning | 2 |
| ep_20261209T155555_q_learning_s3 | q_learning | 3 |
| ep_20261209T160018_q_learning_s4 | q_learning | 4 |
| ep_20261209T160414_q_learning_s5 | q_learning | 5 |
| ep_20261209T160838_q_learning_s6 | q_learning | 6 |
| ep_20261209T161302_q_learning_s7 | q_learning | 7 |
| ep_20261209T161726_q_learning_s8 | q_learning | 8 |
| ep_20261209T162149_q_learning_s9 | q_learning | 9 |
| ep_20261209T162612_q_learning_s10 | q_learning | 10 |
| ep_20261209T163034_q_learning_s11 | q_learning | 11 |
| ep_20261209T163607_q_learning_s12 | q_learning | 12 |
| ep_20261209T164159_q_learning_s13 | q_learning | 13 |
| ep_20261209T164721_q_learning_s14 | q_learning | 14 |
| ep_20261209T165142_q_learning_s15 | q_learning | 15 |
| ep_20261209T165603_q_learning_s16 | q_learning | 16 |
| ep_20261209T170024_q_learning_s17 | q_learning | 17 |
| ep_20261209T170444_q_learning_s18 | q_learning | 18 |
| ep_20261209T170905_q_learning_s19 | q_learning | 19 |
| ep_20261209T171326_q_learning_s20 | q_learning | 20 |
| ep_20261209T171754_q_learning_s21 | q_learning | 21 |
| ep_20261209T172215_q_learning_s22 | q_learning | 22 |
| ep_20261209T172635_q_learning_s23 | q_learning | 23 |
| ep_20261209T173055_q_learning_s24 | q_learning | 24 |
| ep_20261209T173516_q_learning_s25 | q_learning | 25 |
| ep_20261209T173935_q_learning_s26 | q_learning | 26 |
| ep_20261209T174356_q_learning_s27 | q_learning | 27 |
| ep_20261209T174817_q_learning_s28 | q_learning | 28 |
| ep_20261209T175238_q_learning_s29 | q_learning | 29 |
| ep_20261209T175700_q_learning_s30 | q_learning | 30 |
| ep_20261209T180125_dqn_s1 | dqn | 1 |
| ep_20261209T180237_dqn_s2 | dqn | 2 |
| ep_20261209T180349_dqn_s3 | dqn | 3 |
| ep_20261209T180500_dqn_s4 | dqn | 4 |
| ep_20261209T180612_dqn_s5 | dqn | 5 |
| ep_20261209T180724_dqn_s6 | dqn | 6 |
| ep_20261209T180836_dqn_s7 | dqn | 7 |
| ep_20261209T180948_dqn_s8 | dqn | 8 |
| ep_20261209T181100_dqn_s9 | dqn | 9 |
| ep_20261209T181212_dqn_s10 | dqn | 10 |
| ep_20261209T181324_dqn_s11 | dqn | 11 |
| ep_20261209T181436_dqn_s12 | dqn | 12 |
| ep_20261209T181547_dqn_s13 | dqn | 13 |
| ep_20261209T181700_dqn_s14 | dqn | 14 |
| ep_20261209T181812_dqn_s15 | dqn | 15 |
| ep_20261209T181924_dqn_s16 | dqn | 16 |
| ep_20261209T182036_dqn_s17 | dqn | 17 |
| ep_20261209T182149_dqn_s18 | dqn | 18 |
| ep_20261209T182302_dqn_s19 | dqn | 19 |
| ep_20261209T182413_dqn_s20 | dqn | 20 |
| ep_20261209T182526_dqn_s21 | dqn | 21 |
| ep_20261209T182638_dqn_s22 | dqn | 22 |
| ep_20261209T182750_dqn_s23 | dqn | 23 |
| ep_20261209T182903_dqn_s24 | dqn | 24 |
| ep_20261209T183016_dqn_s25 | dqn | 25 |
| ep_20261209T183128_dqn_s26 | dqn | 26 |
| ep_20261209T183240_dqn_s27 | dqn | 27 |
| ep_20261209T183352_dqn_s28 | dqn | 28 |
| ep_20261209T183504_dqn_s29 | dqn | 29 |
| ep_20261209T183616_dqn_s30 | dqn | 30 |

## Artefact paths

- Experiment log: `logs/experiments/exp08_sim_to_real_tiny_office`
- Summary: `logs/experiments/exp08_sim_to_real_tiny_office/summary.json`
- Analysis (critical_coverage): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_critical_coverage.json`
- Analysis (host_coverage): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_host_coverage.json`
- Analysis (service_coverage): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_service_coverage.json`
- Analysis (facts_per_action): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_facts_per_action.json`
- Analysis (step_count): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_step_count.json`
- Analysis (steps_after_critical): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_steps_after_critical.json`
- Analysis (exploitation_success): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_exploitation_success.json`
- Analysis (regret_vs_oracle_steps): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_regret_vs_oracle_steps.json`
- Analysis (policy_divergence_rate): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_policy_divergence_rate.json`
- Analysis (marginal_value_post_critical): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_marginal_value_post_critical.json`
- Analysis (belief_entropy_at_stop): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_belief_entropy_at_stop.json`
- Analysis (marginal_voi_at_stop): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_marginal_voi_at_stop.json`
- Analysis (budget_utilisation): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_budget_utilisation.json`
- Analysis (total_info_gain): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_total_info_gain.json`
- Analysis (info_gain_per_cost): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_info_gain_per_cost.json`
- Analysis (steps_after_sufficiency): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_steps_after_sufficiency.json`
- Analysis (mission_sufficiency_rate): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_mission_sufficiency_rate.json`
- Analysis (knowledge_objects_revealed): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_knowledge_objects_revealed.json`
- Analysis (information_unlocks_fired): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_information_unlocks_fired.json`
- Analysis (unlock_latency): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_unlock_latency.json`
- Analysis (unlock_efficiency): `logs/experiments/exp08_sim_to_real_tiny_office/analysis_unlock_efficiency.json`
