# Instrument validation — exp08_sim_baseline_small_office

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | -----: |
| critical_coverage | 1.0 | 0.98 | 0.79 | 0.2100 |
| host_coverage | 1.0 | 0.9875 | 0.9587 | 0.2100 |
| service_coverage | 0.96 | 0.985 | 0.8125 | 0.5022 |
| facts_per_action | 2.4318 | 1.719 | 1.5238 | 0.8044 |
| step_count | 7.64 | 10.99 | 18.56 | 0.8346 |
| steps_after_critical | 1.32 | nan | nan | 0.7357 |
| exploitation_success | 1.0 | 0.96 | 0.5 | 0.5000 |
| regret_vs_oracle_steps | 1.64 | 4.99 | 12.56 | 0.8346 |
| policy_divergence_rate | 0.3322 | 0.4971 | 0.272 | 0.7199 |
| marginal_value_post_critical | 0.34 | 0.96 | 0.51 | 0.6336 |
| belief_entropy_at_stop | 0.03 | nan | nan | 0.0348 |
| marginal_voi_at_stop | 0.34 | nan | nan | 0.6432 |
| budget_utilisation | 0.41 | 0.4998 | 0.6645 | 0.5231 |
| total_info_gain | 17.68 | 17.76 | 16.01 | 0.4792 |
| info_gain_per_cost | 1.1259 | 0.929 | 0.8027 | 0.4996 |
| steps_after_sufficiency | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.3322 | 0.4971 | 0.272 | 0.7199 |
| marginal_value_post_critical | 0.34 | 0.96 | 0.51 | 0.6336 |
| action_entropy | 1.5583 | 1.7983 | 1.3134 | 0.7107 |
| budget_utilisation | 0.41 | 0.4998 | 0.6645 | 0.5231 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): step_count, regret_vs_oracle_steps, facts_per_action, steps_after_critical, policy_divergence_rate
