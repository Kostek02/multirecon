# Instrument validation — exp05_constructs_stopping_voi

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | human | no_recon | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | ---: | ---: | -----: |
| critical_coverage | 1.0 | 1.0 | 1.0 | 0.0 | 0.94 | 1.0000 |
| host_coverage | 0.996 | 0.786 | 0.8 | 0.0 | 0.906 | 1.0000 |
| service_coverage | 0.812 | 0.67 | 0.8 | 0.0 | 0.866 | 1.0000 |
| facts_per_action | 1.5348 | 0.736 | 2.25 | 0.0 | 1.1512 | 1.0000 |
| step_count | 6.85 | 11.3 | 4.0 | 1.0 | 9.15 | 1.0000 |
| steps_after_critical | 2.71 | 6.72 | 1.0 | nan | nan | 1.0000 |
| exploitation_success | 0.3 | 0.5 | 1.0 | 0.0 | 0.82 | 1.0000 |
| regret_vs_oracle_steps | 2.85 | 7.3 | 0.0 | 0.0 | 5.15 | 1.0000 |
| policy_divergence_rate | 0.3029 | 0.2801 | 0.0 | 1.0 | 0.1882 | 1.0000 |
| marginal_value_post_critical | 1.12 | 0.5 | 0.0 | 0.0 | 1.48 | 0.7300 |
| belief_entropy_at_stop | nan | nan | 1.0 | 2.585 | nan | 1.0000 |
| marginal_voi_at_stop | nan | nan | 0.0 | 0.0 | nan | 0.3300 |
| budget_utilisation | 0.705 | 1.0 | 0.5 | 0.0 | 0.9644 | 1.0000 |
| total_info_gain | 10.04 | 8.28 | 9.0 | 0.0 | 9.85 | 1.0000 |
| info_gain_per_cost | 0.9238 | 0.5175 | 1.125 | 0.0 | 0.6478 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.3029 | 0.2801 | 0.0 | 1.0 | 0.1882 | 1.0000 |
| marginal_value_post_critical | 1.12 | 0.5 | 0.0 | 0.0 | 1.48 | 0.7300 |
| action_entropy | 2.0364 | 1.0474 | 1.5 | 0.0 | 1.5799 | 1.0000 |
| budget_utilisation | 0.705 | 1.0 | 0.5 | 0.0 | 0.9644 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): critical_coverage, host_coverage, service_coverage, facts_per_action, step_count
