# Instrument validation — exp04_deep_encoder_iv_obs_v2

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | -----: |
| critical_coverage | 0.71 | 0.94 | 0.0 | 0.9400 |
| host_coverage | 0.938 | 0.927 | 0.3 | 0.9990 |
| service_coverage | 0.849 | 0.4715 | 0.2165 | 1.0000 |
| facts_per_action | 3.5342 | 1.9702 | 0.4582 | 1.0000 |
| step_count | 11.24 | 16.23 | 23.53 | 1.0000 |
| steps_after_critical | nan | nan | nan | 0.6258 |
| exploitation_success | 0.36 | 0.0 | 0.0 | 0.3600 |
| regret_vs_oracle_steps | 3.24 | 8.23 | 15.53 | 1.0000 |
| policy_divergence_rate | 0.6015 | 0.4859 | 0.2984 | 1.0000 |
| marginal_value_post_critical | 0.09 | 4.47 | 0.0 | 0.8400 |
| belief_entropy_at_stop | nan | nan | nan | 0.0000 |
| marginal_voi_at_stop | nan | nan | nan | 0.0000 |
| budget_utilisation | 0.9977 | 1.0 | 1.0 | 0.0600 |
| total_info_gain | 39.64 | 31.86 | 10.57 | 1.0000 |
| info_gain_per_cost | 1.5282 | 1.2254 | 0.4065 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.6015 | 0.4859 | 0.2984 | 1.0000 |
| marginal_value_post_critical | 0.09 | 4.47 | 0.0 | 0.8400 |
| action_entropy | 1.6273 | 1.3891 | 0.3579 | 1.0000 |
| budget_utilisation | 0.9977 | 1.0 | 1.0 | 0.0600 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): service_coverage, facts_per_action, step_count, regret_vs_oracle_steps, policy_divergence_rate
