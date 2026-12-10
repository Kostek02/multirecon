# Instrument validation — exp08_sim_to_real_small_office

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | -----: |
| critical_coverage | 1.0 | 1.0 | 1.0 | 0.0000 |
| host_coverage | 1.0 | 1.0 | 1.0 | 0.0000 |
| service_coverage | 1.0 | 1.0 | 1.0 | 0.0000 |
| facts_per_action | 3.0 | 2.0 | 2.5714 | 1.0000 |
| step_count | 6.0 | 9.0 | 7.0 | 1.0000 |
| steps_after_critical | 1.0 | 2.0 | 2.0 | 1.0000 |
| exploitation_success | 1.0 | 1.0 | 1.0 | 0.0000 |
| regret_vs_oracle_steps | 0.0 | 3.0 | 1.0 | 1.0000 |
| policy_divergence_rate | 0.0 | 0.5556 | 0.2857 | 1.0000 |
| marginal_value_post_critical | 0.0 | 1.0 | 1.0 | 1.0000 |
| belief_entropy_at_stop | 0.0 | 0.0 | 0.0 | 0.0000 |
| marginal_voi_at_stop | 0.0 | 1.0 | 1.0 | 1.0000 |
| budget_utilisation | 0.325 | 0.4 | 0.35 | 1.0000 |
| total_info_gain | 18.0 | 18.0 | 18.0 | 0.0000 |
| info_gain_per_cost | 1.3846 | 1.125 | 1.2857 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.0 | 0.5556 | 0.2857 | 1.0000 |
| marginal_value_post_critical | 0.0 | 1.0 | 1.0 | 1.0000 |
| action_entropy | 1.4591 | 1.8911 | 1.8424 | 1.0000 |
| budget_utilisation | 0.325 | 0.4 | 0.35 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): facts_per_action, step_count, steps_after_critical, regret_vs_oracle_steps, policy_divergence_rate
