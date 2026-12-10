# Instrument validation — exp08_sim_baseline_tiny_office

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | -----: |
| critical_coverage | 1.0 | 1.0 | 0.98 | 0.0200 |
| host_coverage | 1.0 | 0.9825 | 0.985 | 0.0700 |
| service_coverage | 1.0 | 0.9825 | 0.9675 | 0.0800 |
| facts_per_action | 1.6036 | 1.5925 | 1.7956 | 0.3799 |
| step_count | 5.72 | 5.66 | 7.12 | 0.3973 |
| steps_after_critical | 2.15 | 1.0 | nan | 0.8300 |
| exploitation_success | 1.0 | 1.0 | 0.98 | 0.0200 |
| regret_vs_oracle_steps | 1.72 | 1.66 | 3.12 | 0.3973 |
| policy_divergence_rate | 0.4528 | 0.5688 | 0.3207 | 0.9227 |
| marginal_value_post_critical | 3.14 | 0.0 | 0.37 | 0.8300 |
| belief_entropy_at_stop | 0.0 | 0.07 | nan | 0.0700 |
| marginal_voi_at_stop | 3.14 | 0.0 | nan | 0.8300 |
| budget_utilisation | 0.2096 | 0.1688 | 0.2226 | 0.4781 |
| total_info_gain | 9.0 | 8.86 | 8.81 | 0.0800 |
| info_gain_per_cost | 0.9097 | 1.0964 | 1.0131 | 0.4396 |
| steps_after_sufficiency | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.4528 | 0.5688 | 0.3207 | 0.9227 |
| marginal_value_post_critical | 3.14 | 0.0 | 0.37 | 0.8300 |
| action_entropy | 1.8486 | 1.8832 | 1.9181 | 0.5808 |
| budget_utilisation | 0.2096 | 0.1688 | 0.2226 | 0.4781 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): policy_divergence_rate, policy_divergence_rate, steps_after_critical, marginal_value_post_critical, marginal_voi_at_stop
