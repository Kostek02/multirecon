# Instrument validation — exp05_constructs_information_dependency

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | human | no_recon | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | ---: | ---: | -----: |
| critical_coverage | 1.0 | 0.91 | 1.0 | 0.0 | 0.3 | 1.0000 |
| host_coverage | 1.0 | 0.97 | 0.9375 | 0.0 | 0.7575 | 1.0000 |
| service_coverage | 0.9769 | 0.8244 | 0.9375 | 0.0 | 0.5794 | 1.0000 |
| facts_per_action | 3.9785 | 2.3434 | 5.5 | 0.0 | 1.1523 | 1.0000 |
| step_count | 9.13 | 14.84 | 6.0 | 1.0 | 21.88 | 1.0000 |
| steps_after_critical | 2.8 | nan | 1.0 | nan | nan | 0.8500 |
| exploitation_success | 1.0 | 0.38 | 1.0 | 0.0 | 0.0 | 1.0000 |
| regret_vs_oracle_steps | 3.13 | 8.84 | 0.0 | 0.0 | 15.91 | 1.0000 |
| policy_divergence_rate | 0.3131 | 0.436 | 0.0 | 1.0 | 0.1979 | 1.0000 |
| marginal_value_post_critical | 2.04 | 1.67 | 0.0 | 0.0 | 0.01 | 0.6800 |
| belief_entropy_at_stop | 14.219 | 8.1971 | 17.7824 | 5.4011 | 0.0538 | 1.0000 |
| marginal_voi_at_stop | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0000 |
| budget_utilisation | 0.7087 | 0.843 | 0.4667 | 0.0 | 0.9913 | 1.0000 |
| total_info_gain | 5.7668 | 7.6014 | 2.4112 | 0.0 | 8.1306 | 1.0000 |
| info_gain_per_cost | 0.2638 | 0.2935 | 0.1722 | 0.0 | 0.2717 | 1.0000 |
| steps_after_sufficiency | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0000 |
| mission_sufficiency_rate | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0000 |
| knowledge_objects_revealed | 3.85 | 3.91 | 4.0 | nan | nan | 0.4900 |
| information_unlocks_fired | 2.0 | 2.0 | 2.0 | nan | nan | 0.0500 |
| unlock_latency | 1.17 | 2.15 | 1.0 | nan | nan | 1.0000 |
| unlock_efficiency | 0.2293 | 0.1453 | 0.3333 | nan | nan | 1.0000 |
| policy_divergence_rate | 0.3131 | 0.436 | 0.0 | 1.0 | 0.1979 | 1.0000 |
| marginal_value_post_critical | 2.04 | 1.67 | 0.0 | 0.0 | 0.01 | 0.6800 |
| action_entropy | 1.2837 | 1.3839 | 1.2516 | 0.0 | 0.9021 | 1.0000 |
| budget_utilisation | 0.7087 | 0.843 | 0.4667 | 0.0 | 0.9913 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): critical_coverage, host_coverage, service_coverage, facts_per_action, step_count
