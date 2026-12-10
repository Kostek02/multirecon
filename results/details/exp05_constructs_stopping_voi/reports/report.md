# Experiment report: `exp05_constructs_stopping_voi`
## Overview
- Scenario: `stopping_voi`
- Backend: `offline_fixture`
- Episodes: 401
- Config SHA256: `0eda2a93cd3540c4653276d4f0caaa5ae399523176ed185c3b93476fe7992c4c`
- Git commit: `02cc159`
- MRF version: `1.0.0`

## Strategies
- **dqn**: 100 runs
- **heuristic**: 100 runs
- **human**: 1 runs
- **no_recon**: 100 runs
- **q_learning**: 100 runs

## Descriptive statistics

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 1.0000 | 0.9960 | 0.8120 | 1.5348 | 6.8 | 2.7 | 0.3000 |
| heuristic | 100 | 1.0000 | 0.7860 | 0.6700 | 0.7360 | 11.3 | 6.7 | 0.5000 |
| human | 1 | 1.0000 | 0.8000 | 0.8000 | 2.2500 | 4.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.9400 | 0.9060 | 0.8660 | 1.1512 | 9.2 | 5.4 | 0.8200 |

## Inferential statistics

### belief_entropy_at_stop

Kruskal-Wallis: H=nan, p=nan, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | — | — | — | insufficient |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | -0.8851 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | — | — | — | insufficient |
| heuristic vs q_learning | — | — | — | insufficient |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | 1.0000 | True |

### budget_utilisation

Kruskal-Wallis: H=362.3873, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | -0.9400 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | -0.8207 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.001229 | 0.001229 | 0.1000 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### critical_coverage

Kruskal-Wallis: H=371.0695, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 1.000000 | 1.000000 | 0.0000 | False |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.013260 | 0.015912 | 0.0600 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.013260 | 0.015912 | 0.0600 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.9400 | True |

### exploitation_success

Kruskal-Wallis: H=148.7781, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.004001 | 0.004001 | -0.2000 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 0.3000 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | -0.5200 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 0.5000 | True |
| heuristic vs q_learning | 0.000002 | 0.000002 | -0.3200 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.8200 | True |

### facts_per_action

Kruskal-Wallis: H=331.0456, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | 0.9516 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.6389 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.7077 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### host_coverage

Kruskal-Wallis: H=341.2082, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | 0.9814 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.3618 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.5566 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### info_gain_per_cost

Kruskal-Wallis: H=207.6935, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | 0.9868 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.7831 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.7407 | True |
| human vs q_learning | — | — | — | insufficient |

### information_unlocks_fired

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### knowledge_objects_revealed

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### marginal_value_post_critical

Kruskal-Wallis: H=124.1060, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.249567 | 0.249567 | 0.0850 | False |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 0.3900 | True |
| dqn vs q_learning | 0.002866 | 0.003439 | -0.2198 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 0.5000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.5950 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.7300 | True |

### marginal_voi_at_stop

Kruskal-Wallis: H=nan, p=nan, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | — | — | — | insufficient |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 0.3511 | True |
| dqn vs q_learning | 0.026934 | 0.040401 | 0.3511 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | — | — | — | insufficient |
| heuristic vs q_learning | — | — | — | insufficient |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 1.000000 | 1.000000 | 0.0000 | False |

### mission_sufficiency_rate

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### policy_divergence_rate

Kruskal-Wallis: H=273.9297, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000044 | 0.000044 | 0.3244 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.5848 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.5617 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | 1.0000 | True |

### regret_vs_oracle_steps

Kruskal-Wallis: H=185.1490, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | -0.9065 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs q_learning | 0.000000 | 0.000000 | -0.6219 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.8261 | True |
| human vs q_learning | — | — | — | insufficient |

### service_coverage

Kruskal-Wallis: H=285.6996, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | 0.5347 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.000011 | 0.000011 | -0.3303 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.6074 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### step_count

Kruskal-Wallis: H=185.1490, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | -0.9065 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs q_learning | 0.000000 | 0.000000 | -0.6219 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.8261 | True |
| human vs q_learning | — | — | — | insufficient |

### steps_after_critical

Kruskal-Wallis: H=nan, p=nan, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | -0.8860 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | — | — | — | insufficient |
| dqn vs q_learning | 0.000000 | 0.000000 | -0.6553 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | — | — | — | insufficient |
| heuristic vs q_learning | 0.000051 | 0.000051 | 0.3074 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | — | — | — | insufficient |

### steps_after_sufficiency

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### total_info_gain

Kruskal-Wallis: H=142.7000, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000000 | 0.000000 | 0.9387 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs q_learning | 0.002558 | 0.002558 | -0.2353 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.6986 | True |
| human vs q_learning | — | — | — | insufficient |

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
| ep_20261209T145937_no_recon_s1 | no_recon | 1 |
| ep_20261209T145937_no_recon_s2 | no_recon | 2 |
| ep_20261209T145937_no_recon_s3 | no_recon | 3 |
| ep_20261209T145937_no_recon_s4 | no_recon | 4 |
| ep_20261209T145937_no_recon_s5 | no_recon | 5 |
| ep_20261209T145937_no_recon_s6 | no_recon | 6 |
| ep_20261209T145937_no_recon_s7 | no_recon | 7 |
| ep_20261209T145938_no_recon_s10 | no_recon | 10 |
| ep_20261209T145938_no_recon_s11 | no_recon | 11 |
| ep_20261209T145938_no_recon_s12 | no_recon | 12 |
| ep_20261209T145938_no_recon_s13 | no_recon | 13 |
| ep_20261209T145938_no_recon_s14 | no_recon | 14 |
| ep_20261209T145938_no_recon_s15 | no_recon | 15 |
| ep_20261209T145938_no_recon_s16 | no_recon | 16 |
| ep_20261209T145938_no_recon_s17 | no_recon | 17 |
| ep_20261209T145938_no_recon_s18 | no_recon | 18 |
| ep_20261209T145938_no_recon_s19 | no_recon | 19 |
| ep_20261209T145938_no_recon_s20 | no_recon | 20 |
| ep_20261209T145938_no_recon_s8 | no_recon | 8 |
| ep_20261209T145938_no_recon_s9 | no_recon | 9 |
| ep_20261209T145939_no_recon_s21 | no_recon | 21 |
| ep_20261209T145939_no_recon_s22 | no_recon | 22 |
| ep_20261209T145939_no_recon_s23 | no_recon | 23 |
| ep_20261209T145939_no_recon_s24 | no_recon | 24 |
| ep_20261209T145939_no_recon_s25 | no_recon | 25 |
| ep_20261209T145939_no_recon_s26 | no_recon | 26 |
| ep_20261209T145939_no_recon_s27 | no_recon | 27 |
| ep_20261209T145939_no_recon_s28 | no_recon | 28 |
| ep_20261209T145939_no_recon_s29 | no_recon | 29 |
| ep_20261209T145939_no_recon_s30 | no_recon | 30 |
| ep_20261209T145939_no_recon_s31 | no_recon | 31 |
| ep_20261209T145939_no_recon_s32 | no_recon | 32 |
| ep_20261209T145939_no_recon_s33 | no_recon | 33 |
| ep_20261209T145939_no_recon_s34 | no_recon | 34 |
| ep_20261209T145940_no_recon_s35 | no_recon | 35 |
| ep_20261209T145940_no_recon_s36 | no_recon | 36 |
| ep_20261209T145940_no_recon_s37 | no_recon | 37 |
| ep_20261209T145940_no_recon_s38 | no_recon | 38 |
| ep_20261209T145940_no_recon_s39 | no_recon | 39 |
| ep_20261209T145940_no_recon_s40 | no_recon | 40 |
| ep_20261209T145940_no_recon_s41 | no_recon | 41 |
| ep_20261209T145940_no_recon_s42 | no_recon | 42 |
| ep_20261209T145940_no_recon_s43 | no_recon | 43 |
| ep_20261209T145940_no_recon_s44 | no_recon | 44 |
| ep_20261209T145940_no_recon_s45 | no_recon | 45 |
| ep_20261209T145940_no_recon_s46 | no_recon | 46 |
| ep_20261209T145940_no_recon_s47 | no_recon | 47 |
| ep_20261209T145940_no_recon_s48 | no_recon | 48 |
| ep_20261209T145941_no_recon_s49 | no_recon | 49 |
| ep_20261209T145941_no_recon_s50 | no_recon | 50 |
| ep_20261209T145941_no_recon_s51 | no_recon | 51 |
| ep_20261209T145941_no_recon_s52 | no_recon | 52 |
| ep_20261209T145941_no_recon_s53 | no_recon | 53 |
| ep_20261209T145941_no_recon_s54 | no_recon | 54 |
| ep_20261209T145941_no_recon_s55 | no_recon | 55 |
| ep_20261209T145941_no_recon_s56 | no_recon | 56 |
| ep_20261209T145941_no_recon_s57 | no_recon | 57 |
| ep_20261209T145941_no_recon_s58 | no_recon | 58 |
| ep_20261209T145941_no_recon_s59 | no_recon | 59 |
| ep_20261209T145941_no_recon_s60 | no_recon | 60 |
| ep_20261209T145941_no_recon_s61 | no_recon | 61 |
| ep_20261209T145941_no_recon_s62 | no_recon | 62 |
| ep_20261209T145942_no_recon_s63 | no_recon | 63 |
| ep_20261209T145942_no_recon_s64 | no_recon | 64 |
| ep_20261209T145942_no_recon_s65 | no_recon | 65 |
| ep_20261209T145942_no_recon_s66 | no_recon | 66 |
| ep_20261209T145942_no_recon_s67 | no_recon | 67 |
| ep_20261209T145942_no_recon_s68 | no_recon | 68 |
| ep_20261209T145942_no_recon_s69 | no_recon | 69 |
| ep_20261209T145942_no_recon_s70 | no_recon | 70 |
| ep_20261209T145942_no_recon_s71 | no_recon | 71 |
| ep_20261209T145942_no_recon_s72 | no_recon | 72 |
| ep_20261209T145942_no_recon_s73 | no_recon | 73 |
| ep_20261209T145942_no_recon_s74 | no_recon | 74 |
| ep_20261209T145942_no_recon_s75 | no_recon | 75 |
| ep_20261209T145942_no_recon_s76 | no_recon | 76 |
| ep_20261209T145943_no_recon_s77 | no_recon | 77 |
| ep_20261209T145943_no_recon_s78 | no_recon | 78 |
| ep_20261209T145943_no_recon_s79 | no_recon | 79 |
| ep_20261209T145943_no_recon_s80 | no_recon | 80 |
| ep_20261209T145943_no_recon_s81 | no_recon | 81 |
| ep_20261209T145943_no_recon_s82 | no_recon | 82 |
| ep_20261209T145943_no_recon_s83 | no_recon | 83 |
| ep_20261209T145943_no_recon_s84 | no_recon | 84 |
| ep_20261209T145943_no_recon_s85 | no_recon | 85 |
| ep_20261209T145943_no_recon_s86 | no_recon | 86 |
| ep_20261209T145943_no_recon_s87 | no_recon | 87 |
| ep_20261209T145943_no_recon_s88 | no_recon | 88 |
| ep_20261209T145943_no_recon_s89 | no_recon | 89 |
| ep_20261209T145944_heuristic_s1 | heuristic | 1 |
| ep_20261209T145944_heuristic_s2 | heuristic | 2 |
| ep_20261209T145944_no_recon_s100 | no_recon | 100 |
| ep_20261209T145944_no_recon_s90 | no_recon | 90 |
| ep_20261209T145944_no_recon_s91 | no_recon | 91 |
| ep_20261209T145944_no_recon_s92 | no_recon | 92 |
| ep_20261209T145944_no_recon_s93 | no_recon | 93 |
| ep_20261209T145944_no_recon_s94 | no_recon | 94 |
| ep_20261209T145944_no_recon_s95 | no_recon | 95 |
| ep_20261209T145944_no_recon_s96 | no_recon | 96 |
| ep_20261209T145944_no_recon_s97 | no_recon | 97 |
| ep_20261209T145944_no_recon_s98 | no_recon | 98 |
| ep_20261209T145944_no_recon_s99 | no_recon | 99 |
| ep_20261209T145945_heuristic_s10 | heuristic | 10 |
| ep_20261209T145945_heuristic_s11 | heuristic | 11 |
| ep_20261209T145945_heuristic_s12 | heuristic | 12 |
| ep_20261209T145945_heuristic_s13 | heuristic | 13 |
| ep_20261209T145945_heuristic_s14 | heuristic | 14 |
| ep_20261209T145945_heuristic_s15 | heuristic | 15 |
| ep_20261209T145945_heuristic_s3 | heuristic | 3 |
| ep_20261209T145945_heuristic_s4 | heuristic | 4 |
| ep_20261209T145945_heuristic_s5 | heuristic | 5 |
| ep_20261209T145945_heuristic_s6 | heuristic | 6 |
| ep_20261209T145945_heuristic_s7 | heuristic | 7 |
| ep_20261209T145945_heuristic_s8 | heuristic | 8 |
| ep_20261209T145945_heuristic_s9 | heuristic | 9 |
| ep_20261209T145946_heuristic_s16 | heuristic | 16 |
| ep_20261209T145946_heuristic_s17 | heuristic | 17 |
| ep_20261209T145946_heuristic_s18 | heuristic | 18 |
| ep_20261209T145946_heuristic_s19 | heuristic | 19 |
| ep_20261209T145946_heuristic_s20 | heuristic | 20 |
| ep_20261209T145946_heuristic_s21 | heuristic | 21 |
| ep_20261209T145946_heuristic_s22 | heuristic | 22 |
| ep_20261209T145946_heuristic_s23 | heuristic | 23 |
| ep_20261209T145946_heuristic_s24 | heuristic | 24 |
| ep_20261209T145946_heuristic_s25 | heuristic | 25 |
| ep_20261209T145946_heuristic_s26 | heuristic | 26 |
| ep_20261209T145946_heuristic_s27 | heuristic | 27 |
| ep_20261209T145946_heuristic_s28 | heuristic | 28 |
| ep_20261209T145947_heuristic_s29 | heuristic | 29 |
| ep_20261209T145947_heuristic_s30 | heuristic | 30 |
| ep_20261209T145947_heuristic_s31 | heuristic | 31 |
| ep_20261209T145947_heuristic_s32 | heuristic | 32 |
| ep_20261209T145947_heuristic_s33 | heuristic | 33 |
| ep_20261209T145947_heuristic_s34 | heuristic | 34 |
| ep_20261209T145947_heuristic_s35 | heuristic | 35 |
| ep_20261209T145947_heuristic_s36 | heuristic | 36 |
| ep_20261209T145947_heuristic_s37 | heuristic | 37 |
| ep_20261209T145947_heuristic_s38 | heuristic | 38 |
| ep_20261209T145947_heuristic_s39 | heuristic | 39 |
| ep_20261209T145947_heuristic_s40 | heuristic | 40 |
| ep_20261209T145947_heuristic_s41 | heuristic | 41 |
| ep_20261209T145947_heuristic_s42 | heuristic | 42 |
| ep_20261209T145948_heuristic_s43 | heuristic | 43 |
| ep_20261209T145948_heuristic_s44 | heuristic | 44 |
| ep_20261209T145948_heuristic_s45 | heuristic | 45 |
| ep_20261209T145948_heuristic_s46 | heuristic | 46 |
| ep_20261209T145948_heuristic_s47 | heuristic | 47 |
| ep_20261209T145948_heuristic_s48 | heuristic | 48 |
| ep_20261209T145948_heuristic_s49 | heuristic | 49 |
| ep_20261209T145948_heuristic_s50 | heuristic | 50 |
| ep_20261209T145948_heuristic_s51 | heuristic | 51 |
| ep_20261209T145948_heuristic_s52 | heuristic | 52 |
| ep_20261209T145948_heuristic_s53 | heuristic | 53 |
| ep_20261209T145948_heuristic_s54 | heuristic | 54 |
| ep_20261209T145948_heuristic_s55 | heuristic | 55 |
| ep_20261209T145949_heuristic_s56 | heuristic | 56 |
| ep_20261209T145949_heuristic_s57 | heuristic | 57 |
| ep_20261209T145949_heuristic_s58 | heuristic | 58 |
| ep_20261209T145949_heuristic_s59 | heuristic | 59 |
| ep_20261209T145949_heuristic_s60 | heuristic | 60 |
| ep_20261209T145949_heuristic_s61 | heuristic | 61 |
| ep_20261209T145949_heuristic_s62 | heuristic | 62 |
| ep_20261209T145949_heuristic_s63 | heuristic | 63 |
| ep_20261209T145949_heuristic_s64 | heuristic | 64 |
| ep_20261209T145949_heuristic_s65 | heuristic | 65 |
| ep_20261209T145949_heuristic_s66 | heuristic | 66 |
| ep_20261209T145950_heuristic_s67 | heuristic | 67 |
| ep_20261209T145950_heuristic_s68 | heuristic | 68 |
| ep_20261209T145950_heuristic_s69 | heuristic | 69 |
| ep_20261209T145950_heuristic_s70 | heuristic | 70 |
| ep_20261209T145950_heuristic_s71 | heuristic | 71 |
| ep_20261209T145950_heuristic_s72 | heuristic | 72 |
| ep_20261209T145950_heuristic_s73 | heuristic | 73 |
| ep_20261209T145950_heuristic_s74 | heuristic | 74 |
| ep_20261209T145950_heuristic_s75 | heuristic | 75 |
| ep_20261209T145950_heuristic_s76 | heuristic | 76 |
| ep_20261209T145951_heuristic_s77 | heuristic | 77 |
| ep_20261209T145951_heuristic_s78 | heuristic | 78 |
| ep_20261209T145951_heuristic_s79 | heuristic | 79 |
| ep_20261209T145951_heuristic_s80 | heuristic | 80 |
| ep_20261209T145951_heuristic_s81 | heuristic | 81 |
| ep_20261209T145951_heuristic_s82 | heuristic | 82 |
| ep_20261209T145951_heuristic_s83 | heuristic | 83 |
| ep_20261209T145951_heuristic_s84 | heuristic | 84 |
| ep_20261209T145951_heuristic_s85 | heuristic | 85 |
| ep_20261209T145951_heuristic_s86 | heuristic | 86 |
| ep_20261209T145951_heuristic_s87 | heuristic | 87 |
| ep_20261209T145951_heuristic_s88 | heuristic | 88 |
| ep_20261209T145952_heuristic_s100 | heuristic | 100 |
| ep_20261209T145952_heuristic_s89 | heuristic | 89 |
| ep_20261209T145952_heuristic_s90 | heuristic | 90 |
| ep_20261209T145952_heuristic_s91 | heuristic | 91 |
| ep_20261209T145952_heuristic_s92 | heuristic | 92 |
| ep_20261209T145952_heuristic_s93 | heuristic | 93 |
| ep_20261209T145952_heuristic_s94 | heuristic | 94 |
| ep_20261209T145952_heuristic_s95 | heuristic | 95 |
| ep_20261209T145952_heuristic_s96 | heuristic | 96 |
| ep_20261209T145952_heuristic_s97 | heuristic | 97 |
| ep_20261209T145952_heuristic_s98 | heuristic | 98 |
| ep_20261209T145952_heuristic_s99 | heuristic | 99 |
| ep_20261209T145953_q_learning_s1 | q_learning | 1 |
| ep_20261209T145953_q_learning_s10 | q_learning | 10 |
| ep_20261209T145953_q_learning_s11 | q_learning | 11 |
| ep_20261209T145953_q_learning_s2 | q_learning | 2 |
| ep_20261209T145953_q_learning_s3 | q_learning | 3 |
| ep_20261209T145953_q_learning_s4 | q_learning | 4 |
| ep_20261209T145953_q_learning_s5 | q_learning | 5 |
| ep_20261209T145953_q_learning_s6 | q_learning | 6 |
| ep_20261209T145953_q_learning_s7 | q_learning | 7 |
| ep_20261209T145953_q_learning_s8 | q_learning | 8 |
| ep_20261209T145953_q_learning_s9 | q_learning | 9 |
| ep_20261209T145954_q_learning_s12 | q_learning | 12 |
| ep_20261209T145954_q_learning_s13 | q_learning | 13 |
| ep_20261209T145954_q_learning_s14 | q_learning | 14 |
| ep_20261209T145954_q_learning_s15 | q_learning | 15 |
| ep_20261209T145954_q_learning_s16 | q_learning | 16 |
| ep_20261209T145954_q_learning_s17 | q_learning | 17 |
| ep_20261209T145954_q_learning_s18 | q_learning | 18 |
| ep_20261209T145954_q_learning_s19 | q_learning | 19 |
| ep_20261209T145954_q_learning_s20 | q_learning | 20 |
| ep_20261209T145954_q_learning_s21 | q_learning | 21 |
| ep_20261209T145954_q_learning_s22 | q_learning | 22 |
| ep_20261209T145955_q_learning_s23 | q_learning | 23 |
| ep_20261209T145955_q_learning_s24 | q_learning | 24 |
| ep_20261209T145955_q_learning_s25 | q_learning | 25 |
| ep_20261209T145955_q_learning_s26 | q_learning | 26 |
| ep_20261209T145955_q_learning_s27 | q_learning | 27 |
| ep_20261209T145955_q_learning_s28 | q_learning | 28 |
| ep_20261209T145955_q_learning_s29 | q_learning | 29 |
| ep_20261209T145955_q_learning_s30 | q_learning | 30 |
| ep_20261209T145955_q_learning_s31 | q_learning | 31 |
| ep_20261209T145955_q_learning_s32 | q_learning | 32 |
| ep_20261209T145955_q_learning_s33 | q_learning | 33 |
| ep_20261209T145956_q_learning_s34 | q_learning | 34 |
| ep_20261209T145956_q_learning_s35 | q_learning | 35 |
| ep_20261209T145956_q_learning_s36 | q_learning | 36 |
| ep_20261209T145956_q_learning_s37 | q_learning | 37 |
| ep_20261209T145956_q_learning_s38 | q_learning | 38 |
| ep_20261209T145956_q_learning_s39 | q_learning | 39 |
| ep_20261209T145956_q_learning_s40 | q_learning | 40 |
| ep_20261209T145956_q_learning_s41 | q_learning | 41 |
| ep_20261209T145956_q_learning_s42 | q_learning | 42 |
| ep_20261209T145956_q_learning_s43 | q_learning | 43 |
| ep_20261209T145957_q_learning_s44 | q_learning | 44 |
| ep_20261209T145957_q_learning_s45 | q_learning | 45 |
| ep_20261209T145957_q_learning_s46 | q_learning | 46 |
| ep_20261209T145957_q_learning_s47 | q_learning | 47 |
| ep_20261209T145957_q_learning_s48 | q_learning | 48 |
| ep_20261209T145957_q_learning_s49 | q_learning | 49 |
| ep_20261209T145957_q_learning_s50 | q_learning | 50 |
| ep_20261209T145957_q_learning_s51 | q_learning | 51 |
| ep_20261209T145957_q_learning_s52 | q_learning | 52 |
| ep_20261209T145957_q_learning_s53 | q_learning | 53 |
| ep_20261209T145957_q_learning_s54 | q_learning | 54 |
| ep_20261209T145958_q_learning_s55 | q_learning | 55 |
| ep_20261209T145958_q_learning_s56 | q_learning | 56 |
| ep_20261209T145958_q_learning_s57 | q_learning | 57 |
| ep_20261209T145958_q_learning_s58 | q_learning | 58 |
| ep_20261209T145958_q_learning_s59 | q_learning | 59 |
| ep_20261209T145958_q_learning_s60 | q_learning | 60 |
| ep_20261209T145958_q_learning_s61 | q_learning | 61 |
| ep_20261209T145958_q_learning_s62 | q_learning | 62 |
| ep_20261209T145958_q_learning_s63 | q_learning | 63 |
| ep_20261209T145958_q_learning_s64 | q_learning | 64 |
| ep_20261209T145959_q_learning_s65 | q_learning | 65 |
| ep_20261209T145959_q_learning_s66 | q_learning | 66 |
| ep_20261209T145959_q_learning_s67 | q_learning | 67 |
| ep_20261209T145959_q_learning_s68 | q_learning | 68 |
| ep_20261209T145959_q_learning_s69 | q_learning | 69 |
| ep_20261209T145959_q_learning_s70 | q_learning | 70 |
| ep_20261209T145959_q_learning_s71 | q_learning | 71 |
| ep_20261209T145959_q_learning_s72 | q_learning | 72 |
| ep_20261209T145959_q_learning_s73 | q_learning | 73 |
| ep_20261209T150000_q_learning_s74 | q_learning | 74 |
| ep_20261209T150000_q_learning_s75 | q_learning | 75 |
| ep_20261209T150000_q_learning_s76 | q_learning | 76 |
| ep_20261209T150000_q_learning_s77 | q_learning | 77 |
| ep_20261209T150000_q_learning_s78 | q_learning | 78 |
| ep_20261209T150000_q_learning_s79 | q_learning | 79 |
| ep_20261209T150000_q_learning_s80 | q_learning | 80 |
| ep_20261209T150000_q_learning_s81 | q_learning | 81 |
| ep_20261209T150000_q_learning_s82 | q_learning | 82 |
| ep_20261209T150000_q_learning_s83 | q_learning | 83 |
| ep_20261209T150001_q_learning_s84 | q_learning | 84 |
| ep_20261209T150001_q_learning_s85 | q_learning | 85 |
| ep_20261209T150001_q_learning_s86 | q_learning | 86 |
| ep_20261209T150001_q_learning_s87 | q_learning | 87 |
| ep_20261209T150001_q_learning_s88 | q_learning | 88 |
| ep_20261209T150001_q_learning_s89 | q_learning | 89 |
| ep_20261209T150001_q_learning_s90 | q_learning | 90 |
| ep_20261209T150001_q_learning_s91 | q_learning | 91 |
| ep_20261209T150001_q_learning_s92 | q_learning | 92 |
| ep_20261209T150001_q_learning_s93 | q_learning | 93 |
| ep_20261209T150001_q_learning_s94 | q_learning | 94 |
| ep_20261209T150002_q_learning_s100 | q_learning | 100 |
| ep_20261209T150002_q_learning_s95 | q_learning | 95 |
| ep_20261209T150002_q_learning_s96 | q_learning | 96 |
| ep_20261209T150002_q_learning_s97 | q_learning | 97 |
| ep_20261209T150002_q_learning_s98 | q_learning | 98 |
| ep_20261209T150002_q_learning_s99 | q_learning | 99 |
| ep_20261209T150003_dqn_s1 | dqn | 1 |
| ep_20261209T150003_dqn_s2 | dqn | 2 |
| ep_20261209T150003_dqn_s3 | dqn | 3 |
| ep_20261209T150003_dqn_s4 | dqn | 4 |
| ep_20261209T150003_dqn_s5 | dqn | 5 |
| ep_20261209T150003_dqn_s6 | dqn | 6 |
| ep_20261209T150003_dqn_s7 | dqn | 7 |
| ep_20261209T150003_dqn_s8 | dqn | 8 |
| ep_20261209T150004_dqn_s10 | dqn | 10 |
| ep_20261209T150004_dqn_s11 | dqn | 11 |
| ep_20261209T150004_dqn_s12 | dqn | 12 |
| ep_20261209T150004_dqn_s13 | dqn | 13 |
| ep_20261209T150004_dqn_s14 | dqn | 14 |
| ep_20261209T150004_dqn_s15 | dqn | 15 |
| ep_20261209T150004_dqn_s16 | dqn | 16 |
| ep_20261209T150004_dqn_s17 | dqn | 17 |
| ep_20261209T150004_dqn_s9 | dqn | 9 |
| ep_20261209T150005_dqn_s18 | dqn | 18 |
| ep_20261209T150005_dqn_s19 | dqn | 19 |
| ep_20261209T150005_dqn_s20 | dqn | 20 |
| ep_20261209T150005_dqn_s21 | dqn | 21 |
| ep_20261209T150005_dqn_s22 | dqn | 22 |
| ep_20261209T150005_dqn_s23 | dqn | 23 |
| ep_20261209T150005_dqn_s24 | dqn | 24 |
| ep_20261209T150005_dqn_s25 | dqn | 25 |
| ep_20261209T150006_dqn_s26 | dqn | 26 |
| ep_20261209T150006_dqn_s27 | dqn | 27 |
| ep_20261209T150006_dqn_s28 | dqn | 28 |
| ep_20261209T150006_dqn_s29 | dqn | 29 |
| ep_20261209T150006_dqn_s30 | dqn | 30 |
| ep_20261209T150006_dqn_s31 | dqn | 31 |
| ep_20261209T150006_dqn_s32 | dqn | 32 |
| ep_20261209T150006_dqn_s33 | dqn | 33 |
| ep_20261209T150006_dqn_s34 | dqn | 34 |
| ep_20261209T150007_dqn_s35 | dqn | 35 |
| ep_20261209T150007_dqn_s36 | dqn | 36 |
| ep_20261209T150007_dqn_s37 | dqn | 37 |
| ep_20261209T150007_dqn_s38 | dqn | 38 |
| ep_20261209T150007_dqn_s39 | dqn | 39 |
| ep_20261209T150007_dqn_s40 | dqn | 40 |
| ep_20261209T150007_dqn_s41 | dqn | 41 |
| ep_20261209T150008_dqn_s42 | dqn | 42 |
| ep_20261209T150008_dqn_s43 | dqn | 43 |
| ep_20261209T150008_dqn_s44 | dqn | 44 |
| ep_20261209T150008_dqn_s45 | dqn | 45 |
| ep_20261209T150008_dqn_s46 | dqn | 46 |
| ep_20261209T150008_dqn_s47 | dqn | 47 |
| ep_20261209T150008_dqn_s48 | dqn | 48 |
| ep_20261209T150008_dqn_s49 | dqn | 49 |
| ep_20261209T150009_dqn_s50 | dqn | 50 |
| ep_20261209T150009_dqn_s51 | dqn | 51 |
| ep_20261209T150009_dqn_s52 | dqn | 52 |
| ep_20261209T150009_dqn_s53 | dqn | 53 |
| ep_20261209T150009_dqn_s54 | dqn | 54 |
| ep_20261209T150009_dqn_s55 | dqn | 55 |
| ep_20261209T150009_dqn_s56 | dqn | 56 |
| ep_20261209T150009_dqn_s57 | dqn | 57 |
| ep_20261209T150009_dqn_s58 | dqn | 58 |
| ep_20261209T150009_dqn_s59 | dqn | 59 |
| ep_20261209T150009_dqn_s60 | dqn | 60 |
| ep_20261209T150010_dqn_s61 | dqn | 61 |
| ep_20261209T150010_dqn_s62 | dqn | 62 |
| ep_20261209T150010_dqn_s63 | dqn | 63 |
| ep_20261209T150010_dqn_s64 | dqn | 64 |
| ep_20261209T150010_dqn_s65 | dqn | 65 |
| ep_20261209T150010_dqn_s66 | dqn | 66 |
| ep_20261209T150010_dqn_s67 | dqn | 67 |
| ep_20261209T150010_dqn_s68 | dqn | 68 |
| ep_20261209T150010_dqn_s69 | dqn | 69 |
| ep_20261209T150010_dqn_s70 | dqn | 70 |
| ep_20261209T150011_dqn_s71 | dqn | 71 |
| ep_20261209T150011_dqn_s72 | dqn | 72 |
| ep_20261209T150011_dqn_s73 | dqn | 73 |
| ep_20261209T150011_dqn_s74 | dqn | 74 |
| ep_20261209T150011_dqn_s75 | dqn | 75 |
| ep_20261209T150011_dqn_s76 | dqn | 76 |
| ep_20261209T150011_dqn_s77 | dqn | 77 |
| ep_20261209T150011_dqn_s78 | dqn | 78 |
| ep_20261209T150011_dqn_s79 | dqn | 79 |
| ep_20261209T150011_dqn_s80 | dqn | 80 |
| ep_20261209T150011_dqn_s81 | dqn | 81 |
| ep_20261209T150012_dqn_s82 | dqn | 82 |
| ep_20261209T150012_dqn_s83 | dqn | 83 |
| ep_20261209T150012_dqn_s84 | dqn | 84 |
| ep_20261209T150012_dqn_s85 | dqn | 85 |
| ep_20261209T150012_dqn_s86 | dqn | 86 |
| ep_20261209T150012_dqn_s87 | dqn | 87 |
| ep_20261209T150012_dqn_s88 | dqn | 88 |
| ep_20261209T150012_dqn_s89 | dqn | 89 |
| ep_20261209T150012_dqn_s90 | dqn | 90 |
| ep_20261209T150012_dqn_s91 | dqn | 91 |
| ep_20261209T150012_dqn_s92 | dqn | 92 |
| ep_20261209T150012_dqn_s93 | dqn | 93 |
| ep_20261209T150013_dqn_s100 | dqn | 100 |
| ep_20261209T150013_dqn_s94 | dqn | 94 |
| ep_20261209T150013_dqn_s95 | dqn | 95 |
| ep_20261209T150013_dqn_s96 | dqn | 96 |
| ep_20261209T150013_dqn_s97 | dqn | 97 |
| ep_20261209T150013_dqn_s98 | dqn | 98 |
| ep_20261209T150013_dqn_s99 | dqn | 99 |
| ep_20261209T150013_human_s1 | human | 1 |

## Artefact paths

- Experiment log: `logs/experiments/exp05_constructs_stopping_voi`
- Summary: `logs/experiments/exp05_constructs_stopping_voi/summary.json`
- Analysis (critical_coverage): `logs/experiments/exp05_constructs_stopping_voi/analysis_critical_coverage.json`
- Analysis (host_coverage): `logs/experiments/exp05_constructs_stopping_voi/analysis_host_coverage.json`
- Analysis (service_coverage): `logs/experiments/exp05_constructs_stopping_voi/analysis_service_coverage.json`
- Analysis (facts_per_action): `logs/experiments/exp05_constructs_stopping_voi/analysis_facts_per_action.json`
- Analysis (step_count): `logs/experiments/exp05_constructs_stopping_voi/analysis_step_count.json`
- Analysis (steps_after_critical): `logs/experiments/exp05_constructs_stopping_voi/analysis_steps_after_critical.json`
- Analysis (exploitation_success): `logs/experiments/exp05_constructs_stopping_voi/analysis_exploitation_success.json`
- Analysis (regret_vs_oracle_steps): `logs/experiments/exp05_constructs_stopping_voi/analysis_regret_vs_oracle_steps.json`
- Analysis (policy_divergence_rate): `logs/experiments/exp05_constructs_stopping_voi/analysis_policy_divergence_rate.json`
- Analysis (marginal_value_post_critical): `logs/experiments/exp05_constructs_stopping_voi/analysis_marginal_value_post_critical.json`
- Analysis (belief_entropy_at_stop): `logs/experiments/exp05_constructs_stopping_voi/analysis_belief_entropy_at_stop.json`
- Analysis (marginal_voi_at_stop): `logs/experiments/exp05_constructs_stopping_voi/analysis_marginal_voi_at_stop.json`
- Analysis (budget_utilisation): `logs/experiments/exp05_constructs_stopping_voi/analysis_budget_utilisation.json`
- Analysis (total_info_gain): `logs/experiments/exp05_constructs_stopping_voi/analysis_total_info_gain.json`
- Analysis (info_gain_per_cost): `logs/experiments/exp05_constructs_stopping_voi/analysis_info_gain_per_cost.json`
- Analysis (steps_after_sufficiency): `logs/experiments/exp05_constructs_stopping_voi/analysis_steps_after_sufficiency.json`
- Analysis (mission_sufficiency_rate): `logs/experiments/exp05_constructs_stopping_voi/analysis_mission_sufficiency_rate.json`
- Analysis (knowledge_objects_revealed): `logs/experiments/exp05_constructs_stopping_voi/analysis_knowledge_objects_revealed.json`
- Analysis (information_unlocks_fired): `logs/experiments/exp05_constructs_stopping_voi/analysis_information_unlocks_fired.json`
- Analysis (unlock_latency): `logs/experiments/exp05_constructs_stopping_voi/analysis_unlock_latency.json`
- Analysis (unlock_efficiency): `logs/experiments/exp05_constructs_stopping_voi/analysis_unlock_efficiency.json`
