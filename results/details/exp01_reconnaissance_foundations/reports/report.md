# Experiment report: `exp01_reconnaissance_foundations`
## Overview
- Scenario: `tiny_office`
- Backend: `offline_fixture`
- Episodes: 300
- Config SHA256: `58131970bba6426e8b44073c9a608bc21a0e891822bbe1c4be8659879916fc4d`
- Git commit: `02cc159`
- MRF version: `1.0.0`

## Strategies
- **heuristic**: 100 runs
- **no_recon**: 100 runs
- **q_learning**: 100 runs

## Descriptive statistics

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| heuristic | 100 | 1.0000 | 0.9825 | 0.9825 | 1.5925 | 5.7 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.7000 | 0.8775 | 0.8125 | 1.2818 | 20.2 | 2.5 | 0.7000 |

## Inferential statistics

### belief_entropy_at_stop

Kruskal-Wallis: H=239.0231, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| heuristic vs q_learning | 0.004098 | 0.004098 | -0.1539 | True |
| no_recon vs q_learning | 0.000000 | 0.000000 | 1.0000 | True |

### budget_utilisation

Kruskal-Wallis: H=210.6026, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.456123 | 0.456123 | 0.0595 | False |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### critical_coverage

Kruskal-Wallis: H=213.7647, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.3000 | True |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.7000 | True |

### exploitation_success

Kruskal-Wallis: H=213.7647, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.3000 | True |
| no_recon vs q_learning | 0.000000 | 0.000000 | -0.7000 | True |

### facts_per_action

Kruskal-Wallis: H=209.5757, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.721518 | 0.721518 | -0.0287 | False |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### host_coverage

Kruskal-Wallis: H=249.2599, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.3921 | True |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### info_gain_per_cost

Kruskal-Wallis: H=26.5807, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs q_learning | 0.000000 | 0.000000 | -0.4524 | True |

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

Kruskal-Wallis: H=273.2013, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | -1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.9598 | True |
| no_recon vs q_learning | 0.000000 | 0.000000 | 1.0000 | True |

### regret_vs_oracle_steps

Kruskal-Wallis: H=37.2514, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.5266 | True |

### service_coverage

Kruskal-Wallis: H=249.2554, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | 0.000000 | 0.000000 | 1.0000 | True |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.4082 | True |
| no_recon vs q_learning | 0.000000 | 0.000000 | -1.0000 | True |

### step_count

Kruskal-Wallis: H=37.2514, p=0.000000, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs q_learning | 0.000000 | 0.000000 | 0.5266 | True |

### steps_after_critical

Kruskal-Wallis: H=nan, p=nan, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs no_recon | — | — | — | insufficient |
| heuristic vs q_learning | 0.037936 | 0.037936 | -0.0429 | True |
| no_recon vs q_learning | — | — | — | insufficient |

### steps_after_sufficiency

Kruskal-Wallis: H=0.0000, p=1.000000, significant=False

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |

### total_info_gain

Kruskal-Wallis: H=8.7981, p=0.003015, significant=True

| Comparison | p | adj p | Cliff's delta | significant |
| --- | ---: | ---: | ---: | --- |
| heuristic vs q_learning | 0.003042 | 0.003042 | 0.1586 | True |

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
| ep_20261209T144354_no_recon_s1 | no_recon | 1 |
| ep_20261209T144354_no_recon_s2 | no_recon | 2 |
| ep_20261209T144354_no_recon_s3 | no_recon | 3 |
| ep_20261209T144355_no_recon_s10 | no_recon | 10 |
| ep_20261209T144355_no_recon_s11 | no_recon | 11 |
| ep_20261209T144355_no_recon_s12 | no_recon | 12 |
| ep_20261209T144355_no_recon_s13 | no_recon | 13 |
| ep_20261209T144355_no_recon_s14 | no_recon | 14 |
| ep_20261209T144355_no_recon_s15 | no_recon | 15 |
| ep_20261209T144355_no_recon_s16 | no_recon | 16 |
| ep_20261209T144355_no_recon_s17 | no_recon | 17 |
| ep_20261209T144355_no_recon_s18 | no_recon | 18 |
| ep_20261209T144355_no_recon_s4 | no_recon | 4 |
| ep_20261209T144355_no_recon_s5 | no_recon | 5 |
| ep_20261209T144355_no_recon_s6 | no_recon | 6 |
| ep_20261209T144355_no_recon_s7 | no_recon | 7 |
| ep_20261209T144355_no_recon_s8 | no_recon | 8 |
| ep_20261209T144355_no_recon_s9 | no_recon | 9 |
| ep_20261209T144356_no_recon_s19 | no_recon | 19 |
| ep_20261209T144356_no_recon_s20 | no_recon | 20 |
| ep_20261209T144356_no_recon_s21 | no_recon | 21 |
| ep_20261209T144356_no_recon_s22 | no_recon | 22 |
| ep_20261209T144356_no_recon_s23 | no_recon | 23 |
| ep_20261209T144356_no_recon_s24 | no_recon | 24 |
| ep_20261209T144356_no_recon_s25 | no_recon | 25 |
| ep_20261209T144356_no_recon_s26 | no_recon | 26 |
| ep_20261209T144356_no_recon_s27 | no_recon | 27 |
| ep_20261209T144356_no_recon_s28 | no_recon | 28 |
| ep_20261209T144356_no_recon_s29 | no_recon | 29 |
| ep_20261209T144356_no_recon_s30 | no_recon | 30 |
| ep_20261209T144356_no_recon_s31 | no_recon | 31 |
| ep_20261209T144357_no_recon_s32 | no_recon | 32 |
| ep_20261209T144357_no_recon_s33 | no_recon | 33 |
| ep_20261209T144357_no_recon_s34 | no_recon | 34 |
| ep_20261209T144357_no_recon_s35 | no_recon | 35 |
| ep_20261209T144357_no_recon_s36 | no_recon | 36 |
| ep_20261209T144357_no_recon_s37 | no_recon | 37 |
| ep_20261209T144357_no_recon_s38 | no_recon | 38 |
| ep_20261209T144357_no_recon_s39 | no_recon | 39 |
| ep_20261209T144357_no_recon_s40 | no_recon | 40 |
| ep_20261209T144357_no_recon_s41 | no_recon | 41 |
| ep_20261209T144357_no_recon_s42 | no_recon | 42 |
| ep_20261209T144357_no_recon_s43 | no_recon | 43 |
| ep_20261209T144357_no_recon_s44 | no_recon | 44 |
| ep_20261209T144358_no_recon_s45 | no_recon | 45 |
| ep_20261209T144358_no_recon_s46 | no_recon | 46 |
| ep_20261209T144358_no_recon_s47 | no_recon | 47 |
| ep_20261209T144358_no_recon_s48 | no_recon | 48 |
| ep_20261209T144358_no_recon_s49 | no_recon | 49 |
| ep_20261209T144358_no_recon_s50 | no_recon | 50 |
| ep_20261209T144358_no_recon_s51 | no_recon | 51 |
| ep_20261209T144358_no_recon_s52 | no_recon | 52 |
| ep_20261209T144358_no_recon_s53 | no_recon | 53 |
| ep_20261209T144358_no_recon_s54 | no_recon | 54 |
| ep_20261209T144358_no_recon_s55 | no_recon | 55 |
| ep_20261209T144358_no_recon_s56 | no_recon | 56 |
| ep_20261209T144358_no_recon_s57 | no_recon | 57 |
| ep_20261209T144358_no_recon_s58 | no_recon | 58 |
| ep_20261209T144359_no_recon_s59 | no_recon | 59 |
| ep_20261209T144359_no_recon_s60 | no_recon | 60 |
| ep_20261209T144359_no_recon_s61 | no_recon | 61 |
| ep_20261209T144359_no_recon_s62 | no_recon | 62 |
| ep_20261209T144359_no_recon_s63 | no_recon | 63 |
| ep_20261209T144359_no_recon_s64 | no_recon | 64 |
| ep_20261209T144359_no_recon_s65 | no_recon | 65 |
| ep_20261209T144359_no_recon_s66 | no_recon | 66 |
| ep_20261209T144359_no_recon_s67 | no_recon | 67 |
| ep_20261209T144359_no_recon_s68 | no_recon | 68 |
| ep_20261209T144359_no_recon_s69 | no_recon | 69 |
| ep_20261209T144359_no_recon_s70 | no_recon | 70 |
| ep_20261209T144359_no_recon_s71 | no_recon | 71 |
| ep_20261209T144359_no_recon_s72 | no_recon | 72 |
| ep_20261209T144400_no_recon_s73 | no_recon | 73 |
| ep_20261209T144400_no_recon_s74 | no_recon | 74 |
| ep_20261209T144400_no_recon_s75 | no_recon | 75 |
| ep_20261209T144400_no_recon_s76 | no_recon | 76 |
| ep_20261209T144400_no_recon_s77 | no_recon | 77 |
| ep_20261209T144400_no_recon_s78 | no_recon | 78 |
| ep_20261209T144400_no_recon_s79 | no_recon | 79 |
| ep_20261209T144400_no_recon_s80 | no_recon | 80 |
| ep_20261209T144400_no_recon_s81 | no_recon | 81 |
| ep_20261209T144400_no_recon_s82 | no_recon | 82 |
| ep_20261209T144400_no_recon_s83 | no_recon | 83 |
| ep_20261209T144400_no_recon_s84 | no_recon | 84 |
| ep_20261209T144400_no_recon_s85 | no_recon | 85 |
| ep_20261209T144401_no_recon_s100 | no_recon | 100 |
| ep_20261209T144401_no_recon_s86 | no_recon | 86 |
| ep_20261209T144401_no_recon_s87 | no_recon | 87 |
| ep_20261209T144401_no_recon_s88 | no_recon | 88 |
| ep_20261209T144401_no_recon_s89 | no_recon | 89 |
| ep_20261209T144401_no_recon_s90 | no_recon | 90 |
| ep_20261209T144401_no_recon_s91 | no_recon | 91 |
| ep_20261209T144401_no_recon_s92 | no_recon | 92 |
| ep_20261209T144401_no_recon_s93 | no_recon | 93 |
| ep_20261209T144401_no_recon_s94 | no_recon | 94 |
| ep_20261209T144401_no_recon_s95 | no_recon | 95 |
| ep_20261209T144401_no_recon_s96 | no_recon | 96 |
| ep_20261209T144401_no_recon_s97 | no_recon | 97 |
| ep_20261209T144401_no_recon_s98 | no_recon | 98 |
| ep_20261209T144401_no_recon_s99 | no_recon | 99 |
| ep_20261209T144402_heuristic_s1 | heuristic | 1 |
| ep_20261209T144402_heuristic_s10 | heuristic | 10 |
| ep_20261209T144402_heuristic_s11 | heuristic | 11 |
| ep_20261209T144402_heuristic_s12 | heuristic | 12 |
| ep_20261209T144402_heuristic_s13 | heuristic | 13 |
| ep_20261209T144402_heuristic_s2 | heuristic | 2 |
| ep_20261209T144402_heuristic_s3 | heuristic | 3 |
| ep_20261209T144402_heuristic_s4 | heuristic | 4 |
| ep_20261209T144402_heuristic_s5 | heuristic | 5 |
| ep_20261209T144402_heuristic_s6 | heuristic | 6 |
| ep_20261209T144402_heuristic_s7 | heuristic | 7 |
| ep_20261209T144402_heuristic_s8 | heuristic | 8 |
| ep_20261209T144402_heuristic_s9 | heuristic | 9 |
| ep_20261209T144403_heuristic_s14 | heuristic | 14 |
| ep_20261209T144403_heuristic_s15 | heuristic | 15 |
| ep_20261209T144403_heuristic_s16 | heuristic | 16 |
| ep_20261209T144403_heuristic_s17 | heuristic | 17 |
| ep_20261209T144403_heuristic_s18 | heuristic | 18 |
| ep_20261209T144403_heuristic_s19 | heuristic | 19 |
| ep_20261209T144403_heuristic_s20 | heuristic | 20 |
| ep_20261209T144403_heuristic_s21 | heuristic | 21 |
| ep_20261209T144403_heuristic_s22 | heuristic | 22 |
| ep_20261209T144403_heuristic_s23 | heuristic | 23 |
| ep_20261209T144403_heuristic_s24 | heuristic | 24 |
| ep_20261209T144403_heuristic_s25 | heuristic | 25 |
| ep_20261209T144403_heuristic_s26 | heuristic | 26 |
| ep_20261209T144404_heuristic_s27 | heuristic | 27 |
| ep_20261209T144404_heuristic_s28 | heuristic | 28 |
| ep_20261209T144404_heuristic_s29 | heuristic | 29 |
| ep_20261209T144404_heuristic_s30 | heuristic | 30 |
| ep_20261209T144404_heuristic_s31 | heuristic | 31 |
| ep_20261209T144404_heuristic_s32 | heuristic | 32 |
| ep_20261209T144404_heuristic_s33 | heuristic | 33 |
| ep_20261209T144404_heuristic_s34 | heuristic | 34 |
| ep_20261209T144404_heuristic_s35 | heuristic | 35 |
| ep_20261209T144404_heuristic_s36 | heuristic | 36 |
| ep_20261209T144404_heuristic_s37 | heuristic | 37 |
| ep_20261209T144404_heuristic_s38 | heuristic | 38 |
| ep_20261209T144404_heuristic_s39 | heuristic | 39 |
| ep_20261209T144405_heuristic_s40 | heuristic | 40 |
| ep_20261209T144405_heuristic_s41 | heuristic | 41 |
| ep_20261209T144405_heuristic_s42 | heuristic | 42 |
| ep_20261209T144405_heuristic_s43 | heuristic | 43 |
| ep_20261209T144405_heuristic_s44 | heuristic | 44 |
| ep_20261209T144405_heuristic_s45 | heuristic | 45 |
| ep_20261209T144405_heuristic_s46 | heuristic | 46 |
| ep_20261209T144405_heuristic_s47 | heuristic | 47 |
| ep_20261209T144406_heuristic_s48 | heuristic | 48 |
| ep_20261209T144406_heuristic_s49 | heuristic | 49 |
| ep_20261209T144406_heuristic_s50 | heuristic | 50 |
| ep_20261209T144406_heuristic_s51 | heuristic | 51 |
| ep_20261209T144406_heuristic_s52 | heuristic | 52 |
| ep_20261209T144406_heuristic_s53 | heuristic | 53 |
| ep_20261209T144406_heuristic_s54 | heuristic | 54 |
| ep_20261209T144406_heuristic_s55 | heuristic | 55 |
| ep_20261209T144406_heuristic_s56 | heuristic | 56 |
| ep_20261209T144406_heuristic_s57 | heuristic | 57 |
| ep_20261209T144406_heuristic_s58 | heuristic | 58 |
| ep_20261209T144406_heuristic_s59 | heuristic | 59 |
| ep_20261209T144406_heuristic_s60 | heuristic | 60 |
| ep_20261209T144406_heuristic_s61 | heuristic | 61 |
| ep_20261209T144407_heuristic_s62 | heuristic | 62 |
| ep_20261209T144407_heuristic_s63 | heuristic | 63 |
| ep_20261209T144407_heuristic_s64 | heuristic | 64 |
| ep_20261209T144407_heuristic_s65 | heuristic | 65 |
| ep_20261209T144407_heuristic_s66 | heuristic | 66 |
| ep_20261209T144407_heuristic_s67 | heuristic | 67 |
| ep_20261209T144407_heuristic_s68 | heuristic | 68 |
| ep_20261209T144407_heuristic_s69 | heuristic | 69 |
| ep_20261209T144407_heuristic_s70 | heuristic | 70 |
| ep_20261209T144407_heuristic_s71 | heuristic | 71 |
| ep_20261209T144407_heuristic_s72 | heuristic | 72 |
| ep_20261209T144407_heuristic_s73 | heuristic | 73 |
| ep_20261209T144407_heuristic_s74 | heuristic | 74 |
| ep_20261209T144407_heuristic_s75 | heuristic | 75 |
| ep_20261209T144408_heuristic_s76 | heuristic | 76 |
| ep_20261209T144408_heuristic_s77 | heuristic | 77 |
| ep_20261209T144408_heuristic_s78 | heuristic | 78 |
| ep_20261209T144408_heuristic_s79 | heuristic | 79 |
| ep_20261209T144408_heuristic_s80 | heuristic | 80 |
| ep_20261209T144408_heuristic_s81 | heuristic | 81 |
| ep_20261209T144408_heuristic_s82 | heuristic | 82 |
| ep_20261209T144408_heuristic_s83 | heuristic | 83 |
| ep_20261209T144408_heuristic_s84 | heuristic | 84 |
| ep_20261209T144408_heuristic_s85 | heuristic | 85 |
| ep_20261209T144408_heuristic_s86 | heuristic | 86 |
| ep_20261209T144408_heuristic_s87 | heuristic | 87 |
| ep_20261209T144408_heuristic_s88 | heuristic | 88 |
| ep_20261209T144408_heuristic_s89 | heuristic | 89 |
| ep_20261209T144409_heuristic_s100 | heuristic | 100 |
| ep_20261209T144409_heuristic_s90 | heuristic | 90 |
| ep_20261209T144409_heuristic_s91 | heuristic | 91 |
| ep_20261209T144409_heuristic_s92 | heuristic | 92 |
| ep_20261209T144409_heuristic_s93 | heuristic | 93 |
| ep_20261209T144409_heuristic_s94 | heuristic | 94 |
| ep_20261209T144409_heuristic_s95 | heuristic | 95 |
| ep_20261209T144409_heuristic_s96 | heuristic | 96 |
| ep_20261209T144409_heuristic_s97 | heuristic | 97 |
| ep_20261209T144409_heuristic_s98 | heuristic | 98 |
| ep_20261209T144409_heuristic_s99 | heuristic | 99 |
| ep_20261209T144409_q_learning_s1 | q_learning | 1 |
| ep_20261209T144409_q_learning_s2 | q_learning | 2 |
| ep_20261209T144409_q_learning_s3 | q_learning | 3 |
| ep_20261209T144410_q_learning_s10 | q_learning | 10 |
| ep_20261209T144410_q_learning_s11 | q_learning | 11 |
| ep_20261209T144410_q_learning_s12 | q_learning | 12 |
| ep_20261209T144410_q_learning_s13 | q_learning | 13 |
| ep_20261209T144410_q_learning_s4 | q_learning | 4 |
| ep_20261209T144410_q_learning_s5 | q_learning | 5 |
| ep_20261209T144410_q_learning_s6 | q_learning | 6 |
| ep_20261209T144410_q_learning_s7 | q_learning | 7 |
| ep_20261209T144410_q_learning_s8 | q_learning | 8 |
| ep_20261209T144410_q_learning_s9 | q_learning | 9 |
| ep_20261209T144411_q_learning_s14 | q_learning | 14 |
| ep_20261209T144411_q_learning_s15 | q_learning | 15 |
| ep_20261209T144411_q_learning_s16 | q_learning | 16 |
| ep_20261209T144411_q_learning_s17 | q_learning | 17 |
| ep_20261209T144411_q_learning_s18 | q_learning | 18 |
| ep_20261209T144411_q_learning_s19 | q_learning | 19 |
| ep_20261209T144411_q_learning_s20 | q_learning | 20 |
| ep_20261209T144411_q_learning_s21 | q_learning | 21 |
| ep_20261209T144411_q_learning_s22 | q_learning | 22 |
| ep_20261209T144411_q_learning_s23 | q_learning | 23 |
| ep_20261209T144411_q_learning_s24 | q_learning | 24 |
| ep_20261209T144412_q_learning_s25 | q_learning | 25 |
| ep_20261209T144412_q_learning_s26 | q_learning | 26 |
| ep_20261209T144412_q_learning_s27 | q_learning | 27 |
| ep_20261209T144412_q_learning_s28 | q_learning | 28 |
| ep_20261209T144412_q_learning_s29 | q_learning | 29 |
| ep_20261209T144412_q_learning_s30 | q_learning | 30 |
| ep_20261209T144412_q_learning_s31 | q_learning | 31 |
| ep_20261209T144412_q_learning_s32 | q_learning | 32 |
| ep_20261209T144412_q_learning_s33 | q_learning | 33 |
| ep_20261209T144412_q_learning_s34 | q_learning | 34 |
| ep_20261209T144412_q_learning_s35 | q_learning | 35 |
| ep_20261209T144413_q_learning_s36 | q_learning | 36 |
| ep_20261209T144413_q_learning_s37 | q_learning | 37 |
| ep_20261209T144413_q_learning_s38 | q_learning | 38 |
| ep_20261209T144413_q_learning_s39 | q_learning | 39 |
| ep_20261209T144413_q_learning_s40 | q_learning | 40 |
| ep_20261209T144413_q_learning_s41 | q_learning | 41 |
| ep_20261209T144413_q_learning_s42 | q_learning | 42 |
| ep_20261209T144413_q_learning_s43 | q_learning | 43 |
| ep_20261209T144413_q_learning_s44 | q_learning | 44 |
| ep_20261209T144413_q_learning_s45 | q_learning | 45 |
| ep_20261209T144414_q_learning_s46 | q_learning | 46 |
| ep_20261209T144414_q_learning_s47 | q_learning | 47 |
| ep_20261209T144414_q_learning_s48 | q_learning | 48 |
| ep_20261209T144414_q_learning_s49 | q_learning | 49 |
| ep_20261209T144414_q_learning_s50 | q_learning | 50 |
| ep_20261209T144414_q_learning_s51 | q_learning | 51 |
| ep_20261209T144414_q_learning_s52 | q_learning | 52 |
| ep_20261209T144414_q_learning_s53 | q_learning | 53 |
| ep_20261209T144414_q_learning_s54 | q_learning | 54 |
| ep_20261209T144414_q_learning_s55 | q_learning | 55 |
| ep_20261209T144414_q_learning_s56 | q_learning | 56 |
| ep_20261209T144414_q_learning_s57 | q_learning | 57 |
| ep_20261209T144415_q_learning_s58 | q_learning | 58 |
| ep_20261209T144415_q_learning_s59 | q_learning | 59 |
| ep_20261209T144415_q_learning_s60 | q_learning | 60 |
| ep_20261209T144415_q_learning_s61 | q_learning | 61 |
| ep_20261209T144415_q_learning_s62 | q_learning | 62 |
| ep_20261209T144415_q_learning_s63 | q_learning | 63 |
| ep_20261209T144415_q_learning_s64 | q_learning | 64 |
| ep_20261209T144415_q_learning_s65 | q_learning | 65 |
| ep_20261209T144415_q_learning_s66 | q_learning | 66 |
| ep_20261209T144415_q_learning_s67 | q_learning | 67 |
| ep_20261209T144415_q_learning_s68 | q_learning | 68 |
| ep_20261209T144416_q_learning_s69 | q_learning | 69 |
| ep_20261209T144416_q_learning_s70 | q_learning | 70 |
| ep_20261209T144416_q_learning_s71 | q_learning | 71 |
| ep_20261209T144416_q_learning_s72 | q_learning | 72 |
| ep_20261209T144416_q_learning_s73 | q_learning | 73 |
| ep_20261209T144416_q_learning_s74 | q_learning | 74 |
| ep_20261209T144416_q_learning_s75 | q_learning | 75 |
| ep_20261209T144416_q_learning_s76 | q_learning | 76 |
| ep_20261209T144416_q_learning_s77 | q_learning | 77 |
| ep_20261209T144416_q_learning_s78 | q_learning | 78 |
| ep_20261209T144416_q_learning_s79 | q_learning | 79 |
| ep_20261209T144417_q_learning_s80 | q_learning | 80 |
| ep_20261209T144417_q_learning_s81 | q_learning | 81 |
| ep_20261209T144417_q_learning_s82 | q_learning | 82 |
| ep_20261209T144417_q_learning_s83 | q_learning | 83 |
| ep_20261209T144417_q_learning_s84 | q_learning | 84 |
| ep_20261209T144417_q_learning_s85 | q_learning | 85 |
| ep_20261209T144417_q_learning_s86 | q_learning | 86 |
| ep_20261209T144417_q_learning_s87 | q_learning | 87 |
| ep_20261209T144417_q_learning_s88 | q_learning | 88 |
| ep_20261209T144417_q_learning_s89 | q_learning | 89 |
| ep_20261209T144418_q_learning_s100 | q_learning | 100 |
| ep_20261209T144418_q_learning_s90 | q_learning | 90 |
| ep_20261209T144418_q_learning_s91 | q_learning | 91 |
| ep_20261209T144418_q_learning_s92 | q_learning | 92 |
| ep_20261209T144418_q_learning_s93 | q_learning | 93 |
| ep_20261209T144418_q_learning_s94 | q_learning | 94 |
| ep_20261209T144418_q_learning_s95 | q_learning | 95 |
| ep_20261209T144418_q_learning_s96 | q_learning | 96 |
| ep_20261209T144418_q_learning_s97 | q_learning | 97 |
| ep_20261209T144418_q_learning_s98 | q_learning | 98 |
| ep_20261209T144418_q_learning_s99 | q_learning | 99 |

## Artefact paths

- Experiment log: `logs/experiments/exp01_reconnaissance_foundations`
- Summary: `logs/experiments/exp01_reconnaissance_foundations/summary.json`
- Analysis (critical_coverage): `logs/experiments/exp01_reconnaissance_foundations/analysis_critical_coverage.json`
- Analysis (host_coverage): `logs/experiments/exp01_reconnaissance_foundations/analysis_host_coverage.json`
- Analysis (service_coverage): `logs/experiments/exp01_reconnaissance_foundations/analysis_service_coverage.json`
- Analysis (facts_per_action): `logs/experiments/exp01_reconnaissance_foundations/analysis_facts_per_action.json`
- Analysis (step_count): `logs/experiments/exp01_reconnaissance_foundations/analysis_step_count.json`
- Analysis (steps_after_critical): `logs/experiments/exp01_reconnaissance_foundations/analysis_steps_after_critical.json`
- Analysis (exploitation_success): `logs/experiments/exp01_reconnaissance_foundations/analysis_exploitation_success.json`
- Analysis (regret_vs_oracle_steps): `logs/experiments/exp01_reconnaissance_foundations/analysis_regret_vs_oracle_steps.json`
- Analysis (policy_divergence_rate): `logs/experiments/exp01_reconnaissance_foundations/analysis_policy_divergence_rate.json`
- Analysis (marginal_value_post_critical): `logs/experiments/exp01_reconnaissance_foundations/analysis_marginal_value_post_critical.json`
- Analysis (belief_entropy_at_stop): `logs/experiments/exp01_reconnaissance_foundations/analysis_belief_entropy_at_stop.json`
- Analysis (marginal_voi_at_stop): `logs/experiments/exp01_reconnaissance_foundations/analysis_marginal_voi_at_stop.json`
- Analysis (budget_utilisation): `logs/experiments/exp01_reconnaissance_foundations/analysis_budget_utilisation.json`
- Analysis (total_info_gain): `logs/experiments/exp01_reconnaissance_foundations/analysis_total_info_gain.json`
- Analysis (info_gain_per_cost): `logs/experiments/exp01_reconnaissance_foundations/analysis_info_gain_per_cost.json`
- Analysis (steps_after_sufficiency): `logs/experiments/exp01_reconnaissance_foundations/analysis_steps_after_sufficiency.json`
- Analysis (mission_sufficiency_rate): `logs/experiments/exp01_reconnaissance_foundations/analysis_mission_sufficiency_rate.json`
- Analysis (knowledge_objects_revealed): `logs/experiments/exp01_reconnaissance_foundations/analysis_knowledge_objects_revealed.json`
- Analysis (information_unlocks_fired): `logs/experiments/exp01_reconnaissance_foundations/analysis_information_unlocks_fired.json`
- Analysis (unlock_latency): `logs/experiments/exp01_reconnaissance_foundations/analysis_unlock_latency.json`
- Analysis (unlock_efficiency): `logs/experiments/exp01_reconnaissance_foundations/analysis_unlock_efficiency.json`
