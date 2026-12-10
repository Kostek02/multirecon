# Experiment report: `exp05_constructs_sparse_observation`
## Overview
- Scenario: `sparse_observation_v1`
- Backend: `offline_fixture`
- Episodes: 401
- Config SHA256: `7aa0597e97fdbd7005a6bfaa28bae6ce6a6c112fedc5ee4319b56e0d8d9e4d95`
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
| dqn | 100 | 0.9500 | 0.9025 | 0.6650 | 0.7380 | 10.3 | 5.6 | 0.0000 |
| heuristic | 100 | 1.0000 | 0.9525 | 0.5925 | 0.6757 | 11.0 | 5.2 | 0.0700 |
| human | 1 | 0.0000 | 0.2500 | 0.2500 | 1.0000 | 2.0 | 0.0 | 0.0000 |
| no_recon | 100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.7200 | 0.9200 | 0.6325 | 1.0100 | 8.3 | 3.0 | 0.3600 |

## Inferential statistics

### belief_entropy_at_stop

Kruskal-Wallis: H=148.9071, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000993 | 0.001490 | 1.0000 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| dqn vs q_learning | 0.006128 | 0.007354 | 0.5952 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| heuristic vs q_learning | 0.295526 | 0.295526 | -0.2262 | False |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | 1.0000 | True |

### budget_utilisation

Kruskal-Wallis: H=318.0939, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.843603 | 0.843603 | -0.0070 | False |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.3601 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.3552 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### critical_coverage

Kruskal-Wallis: H=288.3234, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.024173 | 0.024173 | -0.0500 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 0.9500 | True |
| dqn vs q_learning | 0.000012 | 0.000015 | 0.2300 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.2800 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.7200 | True |

### exploitation_success

Kruskal-Wallis: H=92.0995, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.007303 | 0.008763 | -0.0700 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 1.000000 | 1.000000 | 0.0000 | False |
| dqn vs q_learning | 0.000000 | 0.000000 | -0.3600 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.007303 | 0.008763 | 0.0700 | True |
| heuristic vs q_learning | 0.000001 | 0.000001 | -0.2900 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.3600 | True |

### facts_per_action

Kruskal-Wallis: H=249.3095, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000604 | 0.000725 | 0.2772 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.000782 | 0.000782 | -0.2736 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.4339 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### host_coverage

Kruskal-Wallis: H=281.5984, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.001303 | 0.001955 | -0.2021 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.227282 | 0.227282 | -0.0808 | False |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.045587 | 0.054704 | 0.1180 | False |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### info_gain_per_cost

Kruskal-Wallis: H=15.8241, p=0.000366, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.016464 | 0.016464 | 0.1824 | True |
| dqn vs q_learning | 0.008009 | 0.012013 | -0.2259 | True |
| heuristic vs q_learning | 0.000557 | 0.001672 | -0.2994 | True |

### information_unlocks_fired

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### knowledge_objects_revealed

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### marginal_value_post_critical

Kruskal-Wallis: H=28.8969, p=0.000008, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.001226 | 0.001839 | -0.1000 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 1.000000 | 1.000000 | 0.0000 | False |
| dqn vs q_learning | 0.000060 | 0.000180 | -0.1500 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.001226 | 0.001839 | 0.1000 | True |
| heuristic vs q_learning | 0.276367 | 0.331641 | -0.0512 | False |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000060 | 0.000180 | -0.1500 | True |

### marginal_voi_at_stop

Kruskal-Wallis: H=82.0768, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000721 | 0.001081 | -1.0000 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 1.000000 | 1.000000 | 0.0000 | False |
| dqn vs q_learning | 0.302933 | 0.363520 | -0.1429 | False |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000015 | 0.000045 | 0.8333 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000122 | 0.000244 | -0.1429 | True |

### mission_sufficiency_rate

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### policy_divergence_rate

Kruskal-Wallis: H=242.4366, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000017 | 0.000026 | -0.3436 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| dqn vs q_learning | 1.000000 | 1.000000 | 0.0001 | False |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| heuristic vs q_learning | 0.000664 | 0.000797 | 0.2762 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | 1.0000 | True |

### regret_vs_oracle_steps

Kruskal-Wallis: H=70.4429, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.028622 | 0.028622 | -0.1657 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.5206 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.7051 | True |

### service_coverage

Kruskal-Wallis: H=245.9600, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.000531 | 0.000796 | 0.2530 | True |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| dqn vs q_learning | 0.333409 | 0.333409 | 0.0740 | False |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.274378 | 0.329253 | -0.0850 | False |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.9900 | True |

### step_count

Kruskal-Wallis: H=70.4429, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.028622 | 0.028622 | -0.1657 | True |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.5206 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.7051 | True |

### steps_after_critical

Kruskal-Wallis: H=nan, p=nan, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.536619 | 0.536619 | 0.0508 | False |
| dqn vs human | — | — | — | insufficient |
| dqn vs no_recon | — | — | — | insufficient |
| dqn vs q_learning | 0.000000 | 0.000000 | 0.5111 | True |
| heuristic vs human | — | — | — | insufficient |
| heuristic vs no_recon | — | — | — | insufficient |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.5604 | True |
| human vs no_recon | — | — | — | insufficient |
| human vs q_learning | — | — | — | insufficient |
| no_recon vs q_learning | — | — | — | insufficient |

### steps_after_sufficiency

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### total_info_gain

Kruskal-Wallis: H=13.6361, p=0.001094, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | 0.172917 | 0.172917 | 0.1043 | False |
| dqn vs q_learning | 0.004837 | 0.007256 | -0.2382 | True |
| heuristic vs q_learning | 0.000725 | 0.002175 | -0.2910 | True |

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
| ep_20261209T145710_no_recon_s1 | no_recon | 1 |
| ep_20261209T145710_no_recon_s10 | no_recon | 10 |
| ep_20261209T145710_no_recon_s2 | no_recon | 2 |
| ep_20261209T145710_no_recon_s3 | no_recon | 3 |
| ep_20261209T145710_no_recon_s4 | no_recon | 4 |
| ep_20261209T145710_no_recon_s5 | no_recon | 5 |
| ep_20261209T145710_no_recon_s6 | no_recon | 6 |
| ep_20261209T145710_no_recon_s7 | no_recon | 7 |
| ep_20261209T145710_no_recon_s8 | no_recon | 8 |
| ep_20261209T145710_no_recon_s9 | no_recon | 9 |
| ep_20261209T145711_no_recon_s11 | no_recon | 11 |
| ep_20261209T145711_no_recon_s12 | no_recon | 12 |
| ep_20261209T145711_no_recon_s13 | no_recon | 13 |
| ep_20261209T145711_no_recon_s14 | no_recon | 14 |
| ep_20261209T145711_no_recon_s15 | no_recon | 15 |
| ep_20261209T145711_no_recon_s16 | no_recon | 16 |
| ep_20261209T145711_no_recon_s17 | no_recon | 17 |
| ep_20261209T145711_no_recon_s18 | no_recon | 18 |
| ep_20261209T145711_no_recon_s19 | no_recon | 19 |
| ep_20261209T145711_no_recon_s20 | no_recon | 20 |
| ep_20261209T145711_no_recon_s21 | no_recon | 21 |
| ep_20261209T145711_no_recon_s22 | no_recon | 22 |
| ep_20261209T145711_no_recon_s23 | no_recon | 23 |
| ep_20261209T145712_no_recon_s24 | no_recon | 24 |
| ep_20261209T145712_no_recon_s25 | no_recon | 25 |
| ep_20261209T145712_no_recon_s26 | no_recon | 26 |
| ep_20261209T145712_no_recon_s27 | no_recon | 27 |
| ep_20261209T145712_no_recon_s28 | no_recon | 28 |
| ep_20261209T145712_no_recon_s29 | no_recon | 29 |
| ep_20261209T145712_no_recon_s30 | no_recon | 30 |
| ep_20261209T145712_no_recon_s31 | no_recon | 31 |
| ep_20261209T145712_no_recon_s32 | no_recon | 32 |
| ep_20261209T145712_no_recon_s33 | no_recon | 33 |
| ep_20261209T145712_no_recon_s34 | no_recon | 34 |
| ep_20261209T145712_no_recon_s35 | no_recon | 35 |
| ep_20261209T145713_no_recon_s36 | no_recon | 36 |
| ep_20261209T145713_no_recon_s37 | no_recon | 37 |
| ep_20261209T145713_no_recon_s38 | no_recon | 38 |
| ep_20261209T145713_no_recon_s39 | no_recon | 39 |
| ep_20261209T145713_no_recon_s40 | no_recon | 40 |
| ep_20261209T145713_no_recon_s41 | no_recon | 41 |
| ep_20261209T145713_no_recon_s42 | no_recon | 42 |
| ep_20261209T145713_no_recon_s43 | no_recon | 43 |
| ep_20261209T145713_no_recon_s44 | no_recon | 44 |
| ep_20261209T145713_no_recon_s45 | no_recon | 45 |
| ep_20261209T145713_no_recon_s46 | no_recon | 46 |
| ep_20261209T145713_no_recon_s47 | no_recon | 47 |
| ep_20261209T145713_no_recon_s48 | no_recon | 48 |
| ep_20261209T145713_no_recon_s49 | no_recon | 49 |
| ep_20261209T145714_no_recon_s50 | no_recon | 50 |
| ep_20261209T145714_no_recon_s51 | no_recon | 51 |
| ep_20261209T145714_no_recon_s52 | no_recon | 52 |
| ep_20261209T145714_no_recon_s53 | no_recon | 53 |
| ep_20261209T145714_no_recon_s54 | no_recon | 54 |
| ep_20261209T145714_no_recon_s55 | no_recon | 55 |
| ep_20261209T145714_no_recon_s56 | no_recon | 56 |
| ep_20261209T145714_no_recon_s57 | no_recon | 57 |
| ep_20261209T145714_no_recon_s58 | no_recon | 58 |
| ep_20261209T145714_no_recon_s59 | no_recon | 59 |
| ep_20261209T145714_no_recon_s60 | no_recon | 60 |
| ep_20261209T145715_no_recon_s61 | no_recon | 61 |
| ep_20261209T145715_no_recon_s62 | no_recon | 62 |
| ep_20261209T145715_no_recon_s63 | no_recon | 63 |
| ep_20261209T145715_no_recon_s64 | no_recon | 64 |
| ep_20261209T145715_no_recon_s65 | no_recon | 65 |
| ep_20261209T145715_no_recon_s66 | no_recon | 66 |
| ep_20261209T145715_no_recon_s67 | no_recon | 67 |
| ep_20261209T145715_no_recon_s68 | no_recon | 68 |
| ep_20261209T145715_no_recon_s69 | no_recon | 69 |
| ep_20261209T145715_no_recon_s70 | no_recon | 70 |
| ep_20261209T145715_no_recon_s71 | no_recon | 71 |
| ep_20261209T145715_no_recon_s72 | no_recon | 72 |
| ep_20261209T145716_no_recon_s73 | no_recon | 73 |
| ep_20261209T145716_no_recon_s74 | no_recon | 74 |
| ep_20261209T145716_no_recon_s75 | no_recon | 75 |
| ep_20261209T145716_no_recon_s76 | no_recon | 76 |
| ep_20261209T145716_no_recon_s77 | no_recon | 77 |
| ep_20261209T145716_no_recon_s78 | no_recon | 78 |
| ep_20261209T145716_no_recon_s79 | no_recon | 79 |
| ep_20261209T145716_no_recon_s80 | no_recon | 80 |
| ep_20261209T145716_no_recon_s81 | no_recon | 81 |
| ep_20261209T145716_no_recon_s82 | no_recon | 82 |
| ep_20261209T145717_no_recon_s83 | no_recon | 83 |
| ep_20261209T145717_no_recon_s84 | no_recon | 84 |
| ep_20261209T145717_no_recon_s85 | no_recon | 85 |
| ep_20261209T145717_no_recon_s86 | no_recon | 86 |
| ep_20261209T145717_no_recon_s87 | no_recon | 87 |
| ep_20261209T145717_no_recon_s88 | no_recon | 88 |
| ep_20261209T145717_no_recon_s89 | no_recon | 89 |
| ep_20261209T145717_no_recon_s90 | no_recon | 90 |
| ep_20261209T145717_no_recon_s91 | no_recon | 91 |
| ep_20261209T145717_no_recon_s92 | no_recon | 92 |
| ep_20261209T145717_no_recon_s93 | no_recon | 93 |
| ep_20261209T145717_no_recon_s94 | no_recon | 94 |
| ep_20261209T145717_no_recon_s95 | no_recon | 95 |
| ep_20261209T145718_heuristic_s1 | heuristic | 1 |
| ep_20261209T145718_heuristic_s2 | heuristic | 2 |
| ep_20261209T145718_heuristic_s3 | heuristic | 3 |
| ep_20261209T145718_heuristic_s4 | heuristic | 4 |
| ep_20261209T145718_heuristic_s5 | heuristic | 5 |
| ep_20261209T145718_heuristic_s6 | heuristic | 6 |
| ep_20261209T145718_heuristic_s7 | heuristic | 7 |
| ep_20261209T145718_no_recon_s100 | no_recon | 100 |
| ep_20261209T145718_no_recon_s96 | no_recon | 96 |
| ep_20261209T145718_no_recon_s97 | no_recon | 97 |
| ep_20261209T145718_no_recon_s98 | no_recon | 98 |
| ep_20261209T145718_no_recon_s99 | no_recon | 99 |
| ep_20261209T145719_heuristic_s10 | heuristic | 10 |
| ep_20261209T145719_heuristic_s11 | heuristic | 11 |
| ep_20261209T145719_heuristic_s12 | heuristic | 12 |
| ep_20261209T145719_heuristic_s13 | heuristic | 13 |
| ep_20261209T145719_heuristic_s14 | heuristic | 14 |
| ep_20261209T145719_heuristic_s15 | heuristic | 15 |
| ep_20261209T145719_heuristic_s16 | heuristic | 16 |
| ep_20261209T145719_heuristic_s17 | heuristic | 17 |
| ep_20261209T145719_heuristic_s8 | heuristic | 8 |
| ep_20261209T145719_heuristic_s9 | heuristic | 9 |
| ep_20261209T145720_heuristic_s18 | heuristic | 18 |
| ep_20261209T145720_heuristic_s19 | heuristic | 19 |
| ep_20261209T145720_heuristic_s20 | heuristic | 20 |
| ep_20261209T145720_heuristic_s21 | heuristic | 21 |
| ep_20261209T145720_heuristic_s22 | heuristic | 22 |
| ep_20261209T145720_heuristic_s23 | heuristic | 23 |
| ep_20261209T145720_heuristic_s24 | heuristic | 24 |
| ep_20261209T145720_heuristic_s25 | heuristic | 25 |
| ep_20261209T145720_heuristic_s26 | heuristic | 26 |
| ep_20261209T145720_heuristic_s27 | heuristic | 27 |
| ep_20261209T145720_heuristic_s28 | heuristic | 28 |
| ep_20261209T145720_heuristic_s29 | heuristic | 29 |
| ep_20261209T145721_heuristic_s30 | heuristic | 30 |
| ep_20261209T145721_heuristic_s31 | heuristic | 31 |
| ep_20261209T145721_heuristic_s32 | heuristic | 32 |
| ep_20261209T145721_heuristic_s33 | heuristic | 33 |
| ep_20261209T145721_heuristic_s34 | heuristic | 34 |
| ep_20261209T145721_heuristic_s35 | heuristic | 35 |
| ep_20261209T145721_heuristic_s36 | heuristic | 36 |
| ep_20261209T145721_heuristic_s37 | heuristic | 37 |
| ep_20261209T145721_heuristic_s38 | heuristic | 38 |
| ep_20261209T145721_heuristic_s39 | heuristic | 39 |
| ep_20261209T145721_heuristic_s40 | heuristic | 40 |
| ep_20261209T145721_heuristic_s41 | heuristic | 41 |
| ep_20261209T145721_heuristic_s42 | heuristic | 42 |
| ep_20261209T145722_heuristic_s43 | heuristic | 43 |
| ep_20261209T145722_heuristic_s44 | heuristic | 44 |
| ep_20261209T145722_heuristic_s45 | heuristic | 45 |
| ep_20261209T145722_heuristic_s46 | heuristic | 46 |
| ep_20261209T145722_heuristic_s47 | heuristic | 47 |
| ep_20261209T145722_heuristic_s48 | heuristic | 48 |
| ep_20261209T145722_heuristic_s49 | heuristic | 49 |
| ep_20261209T145722_heuristic_s50 | heuristic | 50 |
| ep_20261209T145722_heuristic_s51 | heuristic | 51 |
| ep_20261209T145722_heuristic_s52 | heuristic | 52 |
| ep_20261209T145722_heuristic_s53 | heuristic | 53 |
| ep_20261209T145722_heuristic_s54 | heuristic | 54 |
| ep_20261209T145722_heuristic_s55 | heuristic | 55 |
| ep_20261209T145723_heuristic_s56 | heuristic | 56 |
| ep_20261209T145723_heuristic_s57 | heuristic | 57 |
| ep_20261209T145723_heuristic_s58 | heuristic | 58 |
| ep_20261209T145723_heuristic_s59 | heuristic | 59 |
| ep_20261209T145723_heuristic_s60 | heuristic | 60 |
| ep_20261209T145723_heuristic_s61 | heuristic | 61 |
| ep_20261209T145723_heuristic_s62 | heuristic | 62 |
| ep_20261209T145723_heuristic_s63 | heuristic | 63 |
| ep_20261209T145723_heuristic_s64 | heuristic | 64 |
| ep_20261209T145723_heuristic_s65 | heuristic | 65 |
| ep_20261209T145723_heuristic_s66 | heuristic | 66 |
| ep_20261209T145724_heuristic_s67 | heuristic | 67 |
| ep_20261209T145724_heuristic_s68 | heuristic | 68 |
| ep_20261209T145724_heuristic_s69 | heuristic | 69 |
| ep_20261209T145724_heuristic_s70 | heuristic | 70 |
| ep_20261209T145724_heuristic_s71 | heuristic | 71 |
| ep_20261209T145724_heuristic_s72 | heuristic | 72 |
| ep_20261209T145724_heuristic_s73 | heuristic | 73 |
| ep_20261209T145724_heuristic_s74 | heuristic | 74 |
| ep_20261209T145724_heuristic_s75 | heuristic | 75 |
| ep_20261209T145724_heuristic_s76 | heuristic | 76 |
| ep_20261209T145724_heuristic_s77 | heuristic | 77 |
| ep_20261209T145724_heuristic_s78 | heuristic | 78 |
| ep_20261209T145724_heuristic_s79 | heuristic | 79 |
| ep_20261209T145725_heuristic_s80 | heuristic | 80 |
| ep_20261209T145725_heuristic_s81 | heuristic | 81 |
| ep_20261209T145725_heuristic_s82 | heuristic | 82 |
| ep_20261209T145725_heuristic_s83 | heuristic | 83 |
| ep_20261209T145725_heuristic_s84 | heuristic | 84 |
| ep_20261209T145725_heuristic_s85 | heuristic | 85 |
| ep_20261209T145725_heuristic_s86 | heuristic | 86 |
| ep_20261209T145725_heuristic_s87 | heuristic | 87 |
| ep_20261209T145725_heuristic_s88 | heuristic | 88 |
| ep_20261209T145725_heuristic_s89 | heuristic | 89 |
| ep_20261209T145726_heuristic_s100 | heuristic | 100 |
| ep_20261209T145726_heuristic_s90 | heuristic | 90 |
| ep_20261209T145726_heuristic_s91 | heuristic | 91 |
| ep_20261209T145726_heuristic_s92 | heuristic | 92 |
| ep_20261209T145726_heuristic_s93 | heuristic | 93 |
| ep_20261209T145726_heuristic_s94 | heuristic | 94 |
| ep_20261209T145726_heuristic_s95 | heuristic | 95 |
| ep_20261209T145726_heuristic_s96 | heuristic | 96 |
| ep_20261209T145726_heuristic_s97 | heuristic | 97 |
| ep_20261209T145726_heuristic_s98 | heuristic | 98 |
| ep_20261209T145726_heuristic_s99 | heuristic | 99 |
| ep_20261209T145726_q_learning_s1 | q_learning | 1 |
| ep_20261209T145726_q_learning_s2 | q_learning | 2 |
| ep_20261209T145727_q_learning_s10 | q_learning | 10 |
| ep_20261209T145727_q_learning_s11 | q_learning | 11 |
| ep_20261209T145727_q_learning_s12 | q_learning | 12 |
| ep_20261209T145727_q_learning_s13 | q_learning | 13 |
| ep_20261209T145727_q_learning_s14 | q_learning | 14 |
| ep_20261209T145727_q_learning_s3 | q_learning | 3 |
| ep_20261209T145727_q_learning_s4 | q_learning | 4 |
| ep_20261209T145727_q_learning_s5 | q_learning | 5 |
| ep_20261209T145727_q_learning_s6 | q_learning | 6 |
| ep_20261209T145727_q_learning_s7 | q_learning | 7 |
| ep_20261209T145727_q_learning_s8 | q_learning | 8 |
| ep_20261209T145727_q_learning_s9 | q_learning | 9 |
| ep_20261209T145728_q_learning_s15 | q_learning | 15 |
| ep_20261209T145728_q_learning_s16 | q_learning | 16 |
| ep_20261209T145728_q_learning_s17 | q_learning | 17 |
| ep_20261209T145728_q_learning_s18 | q_learning | 18 |
| ep_20261209T145728_q_learning_s19 | q_learning | 19 |
| ep_20261209T145728_q_learning_s20 | q_learning | 20 |
| ep_20261209T145728_q_learning_s21 | q_learning | 21 |
| ep_20261209T145728_q_learning_s22 | q_learning | 22 |
| ep_20261209T145728_q_learning_s23 | q_learning | 23 |
| ep_20261209T145728_q_learning_s24 | q_learning | 24 |
| ep_20261209T145728_q_learning_s25 | q_learning | 25 |
| ep_20261209T145728_q_learning_s26 | q_learning | 26 |
| ep_20261209T145729_q_learning_s27 | q_learning | 27 |
| ep_20261209T145729_q_learning_s28 | q_learning | 28 |
| ep_20261209T145729_q_learning_s29 | q_learning | 29 |
| ep_20261209T145729_q_learning_s30 | q_learning | 30 |
| ep_20261209T145729_q_learning_s31 | q_learning | 31 |
| ep_20261209T145729_q_learning_s32 | q_learning | 32 |
| ep_20261209T145729_q_learning_s33 | q_learning | 33 |
| ep_20261209T145729_q_learning_s34 | q_learning | 34 |
| ep_20261209T145729_q_learning_s35 | q_learning | 35 |
| ep_20261209T145729_q_learning_s36 | q_learning | 36 |
| ep_20261209T145729_q_learning_s37 | q_learning | 37 |
| ep_20261209T145729_q_learning_s38 | q_learning | 38 |
| ep_20261209T145730_q_learning_s39 | q_learning | 39 |
| ep_20261209T145730_q_learning_s40 | q_learning | 40 |
| ep_20261209T145730_q_learning_s41 | q_learning | 41 |
| ep_20261209T145730_q_learning_s42 | q_learning | 42 |
| ep_20261209T145730_q_learning_s43 | q_learning | 43 |
| ep_20261209T145730_q_learning_s44 | q_learning | 44 |
| ep_20261209T145730_q_learning_s45 | q_learning | 45 |
| ep_20261209T145730_q_learning_s46 | q_learning | 46 |
| ep_20261209T145730_q_learning_s47 | q_learning | 47 |
| ep_20261209T145730_q_learning_s48 | q_learning | 48 |
| ep_20261209T145730_q_learning_s49 | q_learning | 49 |
| ep_20261209T145730_q_learning_s50 | q_learning | 50 |
| ep_20261209T145731_q_learning_s51 | q_learning | 51 |
| ep_20261209T145731_q_learning_s52 | q_learning | 52 |
| ep_20261209T145731_q_learning_s53 | q_learning | 53 |
| ep_20261209T145731_q_learning_s54 | q_learning | 54 |
| ep_20261209T145731_q_learning_s55 | q_learning | 55 |
| ep_20261209T145731_q_learning_s56 | q_learning | 56 |
| ep_20261209T145731_q_learning_s57 | q_learning | 57 |
| ep_20261209T145731_q_learning_s58 | q_learning | 58 |
| ep_20261209T145731_q_learning_s59 | q_learning | 59 |
| ep_20261209T145731_q_learning_s60 | q_learning | 60 |
| ep_20261209T145731_q_learning_s61 | q_learning | 61 |
| ep_20261209T145732_q_learning_s62 | q_learning | 62 |
| ep_20261209T145732_q_learning_s63 | q_learning | 63 |
| ep_20261209T145732_q_learning_s64 | q_learning | 64 |
| ep_20261209T145732_q_learning_s65 | q_learning | 65 |
| ep_20261209T145732_q_learning_s66 | q_learning | 66 |
| ep_20261209T145732_q_learning_s67 | q_learning | 67 |
| ep_20261209T145732_q_learning_s68 | q_learning | 68 |
| ep_20261209T145732_q_learning_s69 | q_learning | 69 |
| ep_20261209T145732_q_learning_s70 | q_learning | 70 |
| ep_20261209T145732_q_learning_s71 | q_learning | 71 |
| ep_20261209T145733_q_learning_s72 | q_learning | 72 |
| ep_20261209T145733_q_learning_s73 | q_learning | 73 |
| ep_20261209T145733_q_learning_s74 | q_learning | 74 |
| ep_20261209T145733_q_learning_s75 | q_learning | 75 |
| ep_20261209T145733_q_learning_s76 | q_learning | 76 |
| ep_20261209T145733_q_learning_s77 | q_learning | 77 |
| ep_20261209T145733_q_learning_s78 | q_learning | 78 |
| ep_20261209T145733_q_learning_s79 | q_learning | 79 |
| ep_20261209T145733_q_learning_s80 | q_learning | 80 |
| ep_20261209T145733_q_learning_s81 | q_learning | 81 |
| ep_20261209T145733_q_learning_s82 | q_learning | 82 |
| ep_20261209T145733_q_learning_s83 | q_learning | 83 |
| ep_20261209T145733_q_learning_s84 | q_learning | 84 |
| ep_20261209T145734_q_learning_s85 | q_learning | 85 |
| ep_20261209T145734_q_learning_s86 | q_learning | 86 |
| ep_20261209T145734_q_learning_s87 | q_learning | 87 |
| ep_20261209T145734_q_learning_s88 | q_learning | 88 |
| ep_20261209T145734_q_learning_s89 | q_learning | 89 |
| ep_20261209T145734_q_learning_s90 | q_learning | 90 |
| ep_20261209T145734_q_learning_s91 | q_learning | 91 |
| ep_20261209T145734_q_learning_s92 | q_learning | 92 |
| ep_20261209T145734_q_learning_s93 | q_learning | 93 |
| ep_20261209T145734_q_learning_s94 | q_learning | 94 |
| ep_20261209T145734_q_learning_s95 | q_learning | 95 |
| ep_20261209T145735_q_learning_s100 | q_learning | 100 |
| ep_20261209T145735_q_learning_s96 | q_learning | 96 |
| ep_20261209T145735_q_learning_s97 | q_learning | 97 |
| ep_20261209T145735_q_learning_s98 | q_learning | 98 |
| ep_20261209T145735_q_learning_s99 | q_learning | 99 |
| ep_20261209T145736_dqn_s1 | dqn | 1 |
| ep_20261209T145736_dqn_s10 | dqn | 10 |
| ep_20261209T145736_dqn_s2 | dqn | 2 |
| ep_20261209T145736_dqn_s3 | dqn | 3 |
| ep_20261209T145736_dqn_s4 | dqn | 4 |
| ep_20261209T145736_dqn_s5 | dqn | 5 |
| ep_20261209T145736_dqn_s6 | dqn | 6 |
| ep_20261209T145736_dqn_s7 | dqn | 7 |
| ep_20261209T145736_dqn_s8 | dqn | 8 |
| ep_20261209T145736_dqn_s9 | dqn | 9 |
| ep_20261209T145737_dqn_s11 | dqn | 11 |
| ep_20261209T145737_dqn_s12 | dqn | 12 |
| ep_20261209T145737_dqn_s13 | dqn | 13 |
| ep_20261209T145737_dqn_s14 | dqn | 14 |
| ep_20261209T145737_dqn_s15 | dqn | 15 |
| ep_20261209T145737_dqn_s16 | dqn | 16 |
| ep_20261209T145737_dqn_s17 | dqn | 17 |
| ep_20261209T145737_dqn_s18 | dqn | 18 |
| ep_20261209T145737_dqn_s19 | dqn | 19 |
| ep_20261209T145737_dqn_s20 | dqn | 20 |
| ep_20261209T145737_dqn_s21 | dqn | 21 |
| ep_20261209T145737_dqn_s22 | dqn | 22 |
| ep_20261209T145738_dqn_s23 | dqn | 23 |
| ep_20261209T145738_dqn_s24 | dqn | 24 |
| ep_20261209T145738_dqn_s25 | dqn | 25 |
| ep_20261209T145738_dqn_s26 | dqn | 26 |
| ep_20261209T145738_dqn_s27 | dqn | 27 |
| ep_20261209T145738_dqn_s28 | dqn | 28 |
| ep_20261209T145738_dqn_s29 | dqn | 29 |
| ep_20261209T145738_dqn_s30 | dqn | 30 |
| ep_20261209T145738_dqn_s31 | dqn | 31 |
| ep_20261209T145738_dqn_s32 | dqn | 32 |
| ep_20261209T145738_dqn_s33 | dqn | 33 |
| ep_20261209T145738_dqn_s34 | dqn | 34 |
| ep_20261209T145739_dqn_s35 | dqn | 35 |
| ep_20261209T145739_dqn_s36 | dqn | 36 |
| ep_20261209T145739_dqn_s37 | dqn | 37 |
| ep_20261209T145739_dqn_s38 | dqn | 38 |
| ep_20261209T145739_dqn_s39 | dqn | 39 |
| ep_20261209T145739_dqn_s40 | dqn | 40 |
| ep_20261209T145739_dqn_s41 | dqn | 41 |
| ep_20261209T145739_dqn_s42 | dqn | 42 |
| ep_20261209T145739_dqn_s43 | dqn | 43 |
| ep_20261209T145739_dqn_s44 | dqn | 44 |
| ep_20261209T145739_dqn_s45 | dqn | 45 |
| ep_20261209T145740_dqn_s46 | dqn | 46 |
| ep_20261209T145740_dqn_s47 | dqn | 47 |
| ep_20261209T145740_dqn_s48 | dqn | 48 |
| ep_20261209T145740_dqn_s49 | dqn | 49 |
| ep_20261209T145740_dqn_s50 | dqn | 50 |
| ep_20261209T145740_dqn_s51 | dqn | 51 |
| ep_20261209T145740_dqn_s52 | dqn | 52 |
| ep_20261209T145740_dqn_s53 | dqn | 53 |
| ep_20261209T145740_dqn_s54 | dqn | 54 |
| ep_20261209T145740_dqn_s55 | dqn | 55 |
| ep_20261209T145740_dqn_s56 | dqn | 56 |
| ep_20261209T145741_dqn_s57 | dqn | 57 |
| ep_20261209T145741_dqn_s58 | dqn | 58 |
| ep_20261209T145741_dqn_s59 | dqn | 59 |
| ep_20261209T145741_dqn_s60 | dqn | 60 |
| ep_20261209T145741_dqn_s61 | dqn | 61 |
| ep_20261209T145741_dqn_s62 | dqn | 62 |
| ep_20261209T145741_dqn_s63 | dqn | 63 |
| ep_20261209T145741_dqn_s64 | dqn | 64 |
| ep_20261209T145741_dqn_s65 | dqn | 65 |
| ep_20261209T145741_dqn_s66 | dqn | 66 |
| ep_20261209T145741_dqn_s67 | dqn | 67 |
| ep_20261209T145742_dqn_s68 | dqn | 68 |
| ep_20261209T145742_dqn_s69 | dqn | 69 |
| ep_20261209T145742_dqn_s70 | dqn | 70 |
| ep_20261209T145742_dqn_s71 | dqn | 71 |
| ep_20261209T145742_dqn_s72 | dqn | 72 |
| ep_20261209T145742_dqn_s73 | dqn | 73 |
| ep_20261209T145742_dqn_s74 | dqn | 74 |
| ep_20261209T145742_dqn_s75 | dqn | 75 |
| ep_20261209T145742_dqn_s76 | dqn | 76 |
| ep_20261209T145742_dqn_s77 | dqn | 77 |
| ep_20261209T145742_dqn_s78 | dqn | 78 |
| ep_20261209T145743_dqn_s79 | dqn | 79 |
| ep_20261209T145743_dqn_s80 | dqn | 80 |
| ep_20261209T145743_dqn_s81 | dqn | 81 |
| ep_20261209T145743_dqn_s82 | dqn | 82 |
| ep_20261209T145743_dqn_s83 | dqn | 83 |
| ep_20261209T145743_dqn_s84 | dqn | 84 |
| ep_20261209T145743_dqn_s85 | dqn | 85 |
| ep_20261209T145743_dqn_s86 | dqn | 86 |
| ep_20261209T145743_dqn_s87 | dqn | 87 |
| ep_20261209T145743_dqn_s88 | dqn | 88 |
| ep_20261209T145743_dqn_s89 | dqn | 89 |
| ep_20261209T145743_dqn_s90 | dqn | 90 |
| ep_20261209T145744_dqn_s100 | dqn | 100 |
| ep_20261209T145744_dqn_s91 | dqn | 91 |
| ep_20261209T145744_dqn_s92 | dqn | 92 |
| ep_20261209T145744_dqn_s93 | dqn | 93 |
| ep_20261209T145744_dqn_s94 | dqn | 94 |
| ep_20261209T145744_dqn_s95 | dqn | 95 |
| ep_20261209T145744_dqn_s96 | dqn | 96 |
| ep_20261209T145744_dqn_s97 | dqn | 97 |
| ep_20261209T145744_dqn_s98 | dqn | 98 |
| ep_20261209T145744_dqn_s99 | dqn | 99 |
| ep_20261209T145744_human_s1 | human | 1 |

## Artefact paths

- Experiment log: `logs/experiments/exp05_constructs_sparse_observation`
- Summary: `logs/experiments/exp05_constructs_sparse_observation/summary.json`
- Analysis (critical_coverage): `logs/experiments/exp05_constructs_sparse_observation/analysis_critical_coverage.json`
- Analysis (host_coverage): `logs/experiments/exp05_constructs_sparse_observation/analysis_host_coverage.json`
- Analysis (service_coverage): `logs/experiments/exp05_constructs_sparse_observation/analysis_service_coverage.json`
- Analysis (facts_per_action): `logs/experiments/exp05_constructs_sparse_observation/analysis_facts_per_action.json`
- Analysis (step_count): `logs/experiments/exp05_constructs_sparse_observation/analysis_step_count.json`
- Analysis (steps_after_critical): `logs/experiments/exp05_constructs_sparse_observation/analysis_steps_after_critical.json`
- Analysis (exploitation_success): `logs/experiments/exp05_constructs_sparse_observation/analysis_exploitation_success.json`
- Analysis (regret_vs_oracle_steps): `logs/experiments/exp05_constructs_sparse_observation/analysis_regret_vs_oracle_steps.json`
- Analysis (policy_divergence_rate): `logs/experiments/exp05_constructs_sparse_observation/analysis_policy_divergence_rate.json`
- Analysis (marginal_value_post_critical): `logs/experiments/exp05_constructs_sparse_observation/analysis_marginal_value_post_critical.json`
- Analysis (belief_entropy_at_stop): `logs/experiments/exp05_constructs_sparse_observation/analysis_belief_entropy_at_stop.json`
- Analysis (marginal_voi_at_stop): `logs/experiments/exp05_constructs_sparse_observation/analysis_marginal_voi_at_stop.json`
- Analysis (budget_utilisation): `logs/experiments/exp05_constructs_sparse_observation/analysis_budget_utilisation.json`
- Analysis (total_info_gain): `logs/experiments/exp05_constructs_sparse_observation/analysis_total_info_gain.json`
- Analysis (info_gain_per_cost): `logs/experiments/exp05_constructs_sparse_observation/analysis_info_gain_per_cost.json`
- Analysis (steps_after_sufficiency): `logs/experiments/exp05_constructs_sparse_observation/analysis_steps_after_sufficiency.json`
- Analysis (mission_sufficiency_rate): `logs/experiments/exp05_constructs_sparse_observation/analysis_mission_sufficiency_rate.json`
- Analysis (knowledge_objects_revealed): `logs/experiments/exp05_constructs_sparse_observation/analysis_knowledge_objects_revealed.json`
- Analysis (information_unlocks_fired): `logs/experiments/exp05_constructs_sparse_observation/analysis_information_unlocks_fired.json`
- Analysis (unlock_latency): `logs/experiments/exp05_constructs_sparse_observation/analysis_unlock_latency.json`
- Analysis (unlock_efficiency): `logs/experiments/exp05_constructs_sparse_observation/analysis_unlock_efficiency.json`
