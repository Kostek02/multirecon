# Instrument validation — exp05_constructs_budget_pressure

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | human | no_recon | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | ---: | ---: | -----: |
| critical_coverage | 0.99 | 0.83 | 1.0 | 0.0 | 0.95 | 1.0000 |
| host_coverage | 0.995 | 0.8775 | 1.0 | 0.0 | 0.965 | 1.0000 |
| service_coverage | 0.8625 | 0.6375 | 1.0 | 0.0 | 0.8375 | 1.0000 |
| facts_per_action | 1.8758 | 0.6834 | 2.25 | 0.0 | 1.508 | 1.0000 |
| step_count | 4.61 | 10.17 | 4.0 | 1.0 | 6.28 | 1.0000 |
| steps_after_critical | nan | nan | 1.0 | nan | nan | 0.8300 |
| exploitation_success | 0.46 | 0.0 | 1.0 | 0.0 | 0.46 | 1.0000 |
| regret_vs_oracle_steps | 0.61 | 6.17 | 0.0 | 0.0 | 2.28 | 1.0000 |
| policy_divergence_rate | 0.2255 | 0.3938 | 0.0 | 1.0 | 0.1757 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0000 |
| belief_entropy_at_stop | nan | nan | 0.0 | 2.585 | nan | 1.0000 |
| marginal_voi_at_stop | nan | nan | 0.0 | 0.0 | nan | 0.0000 |
| budget_utilisation | 0.7261 | 1.0 | 0.6154 | 0.0 | 0.8385 | 1.0000 |
| total_info_gain | 8.43 | 6.89 | 9.0 | 0.0 | 8.18 | 1.0000 |
| info_gain_per_cost | 0.9246 | 0.53 | 1.125 | 0.0 | 0.8074 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.2255 | 0.3938 | 0.0 | 1.0 | 0.1757 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0000 |
| action_entropy | 1.691 | 0.8399 | 1.5 | 0.0 | 1.398 | 1.0000 |
| budget_utilisation | 0.7261 | 1.0 | 0.6154 | 0.0 | 0.8385 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): critical_coverage, host_coverage, service_coverage, facts_per_action, step_count
