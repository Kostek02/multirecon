# Instrument validation — exp04_deep_encoder_iv_obs_v1

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | -----: |
| critical_coverage | 0.0 | 0.94 | 0.53 | 0.9400 |
| host_coverage | 0.6425 | 0.927 | 0.906 | 0.8969 |
| service_coverage | 0.64 | 0.4715 | 0.66 | 0.8057 |
| facts_per_action | 2.8622 | 1.9702 | 2.9489 | 0.9695 |
| step_count | 10.33 | 16.23 | 12.16 | 1.0000 |
| steps_after_critical | nan | nan | nan | 0.4416 |
| exploitation_success | 0.0 | 0.0 | 0.26 | 0.2600 |
| regret_vs_oracle_steps | 2.33 | 8.23 | 4.34 | 1.0000 |
| policy_divergence_rate | 0.6201 | 0.4859 | 0.5795 | 0.7520 |
| marginal_value_post_critical | 0.0 | 4.47 | 0.77 | 0.8400 |
| belief_entropy_at_stop | nan | nan | nan | 0.0000 |
| marginal_voi_at_stop | nan | nan | nan | 0.0000 |
| budget_utilisation | 1.0 | 1.0 | 0.9485 | 0.3700 |
| total_info_gain | 29.47 | 31.86 | 34.76 | 0.5930 |
| info_gain_per_cost | 1.1335 | 1.2254 | 1.4184 | 0.7271 |
| steps_after_sufficiency | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.6201 | 0.4859 | 0.5795 | 0.7520 |
| marginal_value_post_critical | 0.0 | 4.47 | 0.77 | 0.8400 |
| action_entropy | 1.1956 | 1.3891 | 1.7624 | 0.7629 |
| budget_utilisation | 1.0 | 1.0 | 0.9485 | 0.3700 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): step_count, regret_vs_oracle_steps, facts_per_action, critical_coverage, host_coverage
