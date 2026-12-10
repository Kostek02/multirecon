# Experiment report: `exp08_sim_to_real_small_office`
## Overview
- Scenario: `small_office`
- Backend: `live`
- Episodes: 90
- Config SHA256: `2f57c4d9294636c44a2695a8c78a237970a516a443931e59773d1a54218bfdbd`
- Git commit: `02cc159`
- MRF version: `1.0.0`

## Strategies
- **dqn**: 30 runs
- **heuristic**: 30 runs
- **q_learning**: 30 runs

## Descriptive statistics

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 30 | 1.0000 | 1.0000 | 1.0000 | 3.0000 | 6.0 | 1.0 | 1.0000 |
| heuristic | 30 | 1.0000 | 1.0000 | 1.0000 | 2.0000 | 9.0 | 2.0 | 1.0000 |
| q_learning | 30 | 1.0000 | 1.0000 | 1.0000 | 2.5714 | 7.0 | 2.0 | 1.0000 |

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
| ep_20261209T211907_heuristic_s1 | heuristic | 1 |
| ep_20261209T211958_heuristic_s2 | heuristic | 2 |
| ep_20261209T212049_heuristic_s3 | heuristic | 3 |
| ep_20261209T212140_heuristic_s4 | heuristic | 4 |
| ep_20261209T212230_heuristic_s5 | heuristic | 5 |
| ep_20261209T212322_heuristic_s6 | heuristic | 6 |
| ep_20261209T212413_heuristic_s7 | heuristic | 7 |
| ep_20261209T212504_heuristic_s8 | heuristic | 8 |
| ep_20261209T212555_heuristic_s9 | heuristic | 9 |
| ep_20261209T212646_heuristic_s10 | heuristic | 10 |
| ep_20261209T212737_heuristic_s11 | heuristic | 11 |
| ep_20261209T212827_heuristic_s12 | heuristic | 12 |
| ep_20261209T212918_heuristic_s13 | heuristic | 13 |
| ep_20261209T213011_heuristic_s14 | heuristic | 14 |
| ep_20261209T213101_heuristic_s15 | heuristic | 15 |
| ep_20261209T213151_heuristic_s16 | heuristic | 16 |
| ep_20261209T213242_heuristic_s17 | heuristic | 17 |
| ep_20261209T213332_heuristic_s18 | heuristic | 18 |
| ep_20261209T213423_heuristic_s19 | heuristic | 19 |
| ep_20261209T213513_heuristic_s20 | heuristic | 20 |
| ep_20261209T213604_heuristic_s21 | heuristic | 21 |
| ep_20261209T213655_heuristic_s22 | heuristic | 22 |
| ep_20261209T213745_heuristic_s23 | heuristic | 23 |
| ep_20261209T213835_heuristic_s24 | heuristic | 24 |
| ep_20261209T213926_heuristic_s25 | heuristic | 25 |
| ep_20261209T214017_heuristic_s26 | heuristic | 26 |
| ep_20261209T214107_heuristic_s27 | heuristic | 27 |
| ep_20261209T214158_heuristic_s28 | heuristic | 28 |
| ep_20261209T214248_heuristic_s29 | heuristic | 29 |
| ep_20261209T214338_heuristic_s30 | heuristic | 30 |
| ep_20261209T214429_q_learning_s1 | q_learning | 1 |
| ep_20261209T214504_q_learning_s2 | q_learning | 2 |
| ep_20261209T214539_q_learning_s3 | q_learning | 3 |
| ep_20261209T214614_q_learning_s4 | q_learning | 4 |
| ep_20261209T214649_q_learning_s5 | q_learning | 5 |
| ep_20261209T214724_q_learning_s6 | q_learning | 6 |
| ep_20261209T214759_q_learning_s7 | q_learning | 7 |
| ep_20261209T214836_q_learning_s8 | q_learning | 8 |
| ep_20261209T214911_q_learning_s9 | q_learning | 9 |
| ep_20261209T214946_q_learning_s10 | q_learning | 10 |
| ep_20261209T215021_q_learning_s11 | q_learning | 11 |
| ep_20261209T215057_q_learning_s12 | q_learning | 12 |
| ep_20261209T215133_q_learning_s13 | q_learning | 13 |
| ep_20261209T215209_q_learning_s14 | q_learning | 14 |
| ep_20261209T215244_q_learning_s15 | q_learning | 15 |
| ep_20261209T215320_q_learning_s16 | q_learning | 16 |
| ep_20261209T215355_q_learning_s17 | q_learning | 17 |
| ep_20261209T215430_q_learning_s18 | q_learning | 18 |
| ep_20261209T215506_q_learning_s19 | q_learning | 19 |
| ep_20261209T215541_q_learning_s20 | q_learning | 20 |
| ep_20261209T215617_q_learning_s21 | q_learning | 21 |
| ep_20261209T215652_q_learning_s22 | q_learning | 22 |
| ep_20261209T215727_q_learning_s23 | q_learning | 23 |
| ep_20261209T215803_q_learning_s24 | q_learning | 24 |
| ep_20261209T215839_q_learning_s25 | q_learning | 25 |
| ep_20261209T215914_q_learning_s26 | q_learning | 26 |
| ep_20261209T215949_q_learning_s27 | q_learning | 27 |
| ep_20261209T220025_q_learning_s28 | q_learning | 28 |
| ep_20261209T220101_q_learning_s29 | q_learning | 29 |
| ep_20261209T220136_q_learning_s30 | q_learning | 30 |
| ep_20261209T220212_dqn_s1 | dqn | 1 |
| ep_20261209T220244_dqn_s2 | dqn | 2 |
| ep_20261209T220315_dqn_s3 | dqn | 3 |
| ep_20261209T220347_dqn_s4 | dqn | 4 |
| ep_20261209T220419_dqn_s5 | dqn | 5 |
| ep_20261209T220450_dqn_s6 | dqn | 6 |
| ep_20261209T220522_dqn_s7 | dqn | 7 |
| ep_20261209T220553_dqn_s8 | dqn | 8 |
| ep_20261209T220625_dqn_s9 | dqn | 9 |
| ep_20261209T220657_dqn_s10 | dqn | 10 |
| ep_20261209T220729_dqn_s11 | dqn | 11 |
| ep_20261209T220800_dqn_s12 | dqn | 12 |
| ep_20261209T220832_dqn_s13 | dqn | 13 |
| ep_20261209T220904_dqn_s14 | dqn | 14 |
| ep_20261209T220935_dqn_s15 | dqn | 15 |
| ep_20261209T221007_dqn_s16 | dqn | 16 |
| ep_20261209T221039_dqn_s17 | dqn | 17 |
| ep_20261209T221111_dqn_s18 | dqn | 18 |
| ep_20261209T221143_dqn_s19 | dqn | 19 |
| ep_20261209T221214_dqn_s20 | dqn | 20 |
| ep_20261209T221246_dqn_s21 | dqn | 21 |
| ep_20261209T221318_dqn_s22 | dqn | 22 |
| ep_20261209T221349_dqn_s23 | dqn | 23 |
| ep_20261209T221421_dqn_s24 | dqn | 24 |
| ep_20261209T221453_dqn_s25 | dqn | 25 |
| ep_20261209T221525_dqn_s26 | dqn | 26 |
| ep_20261209T221557_dqn_s27 | dqn | 27 |
| ep_20261209T221629_dqn_s28 | dqn | 28 |
| ep_20261209T221701_dqn_s29 | dqn | 29 |
| ep_20261209T221733_dqn_s30 | dqn | 30 |

## Artefact paths

- Experiment log: `logs/experiments/exp08_sim_to_real_small_office`
- Summary: `logs/experiments/exp08_sim_to_real_small_office/summary.json`
- Analysis (critical_coverage): `logs/experiments/exp08_sim_to_real_small_office/analysis_critical_coverage.json`
- Analysis (host_coverage): `logs/experiments/exp08_sim_to_real_small_office/analysis_host_coverage.json`
- Analysis (service_coverage): `logs/experiments/exp08_sim_to_real_small_office/analysis_service_coverage.json`
- Analysis (facts_per_action): `logs/experiments/exp08_sim_to_real_small_office/analysis_facts_per_action.json`
- Analysis (step_count): `logs/experiments/exp08_sim_to_real_small_office/analysis_step_count.json`
- Analysis (steps_after_critical): `logs/experiments/exp08_sim_to_real_small_office/analysis_steps_after_critical.json`
- Analysis (exploitation_success): `logs/experiments/exp08_sim_to_real_small_office/analysis_exploitation_success.json`
- Analysis (regret_vs_oracle_steps): `logs/experiments/exp08_sim_to_real_small_office/analysis_regret_vs_oracle_steps.json`
- Analysis (policy_divergence_rate): `logs/experiments/exp08_sim_to_real_small_office/analysis_policy_divergence_rate.json`
- Analysis (marginal_value_post_critical): `logs/experiments/exp08_sim_to_real_small_office/analysis_marginal_value_post_critical.json`
- Analysis (belief_entropy_at_stop): `logs/experiments/exp08_sim_to_real_small_office/analysis_belief_entropy_at_stop.json`
- Analysis (marginal_voi_at_stop): `logs/experiments/exp08_sim_to_real_small_office/analysis_marginal_voi_at_stop.json`
- Analysis (budget_utilisation): `logs/experiments/exp08_sim_to_real_small_office/analysis_budget_utilisation.json`
- Analysis (total_info_gain): `logs/experiments/exp08_sim_to_real_small_office/analysis_total_info_gain.json`
- Analysis (info_gain_per_cost): `logs/experiments/exp08_sim_to_real_small_office/analysis_info_gain_per_cost.json`
- Analysis (steps_after_sufficiency): `logs/experiments/exp08_sim_to_real_small_office/analysis_steps_after_sufficiency.json`
- Analysis (mission_sufficiency_rate): `logs/experiments/exp08_sim_to_real_small_office/analysis_mission_sufficiency_rate.json`
- Analysis (knowledge_objects_revealed): `logs/experiments/exp08_sim_to_real_small_office/analysis_knowledge_objects_revealed.json`
- Analysis (information_unlocks_fired): `logs/experiments/exp08_sim_to_real_small_office/analysis_information_unlocks_fired.json`
- Analysis (unlock_latency): `logs/experiments/exp08_sim_to_real_small_office/analysis_unlock_latency.json`
- Analysis (unlock_efficiency): `logs/experiments/exp08_sim_to_real_small_office/analysis_unlock_efficiency.json`
