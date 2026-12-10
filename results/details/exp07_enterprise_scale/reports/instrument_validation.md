# Instrument validation — exp07_enterprise_scale

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | human | no_recon | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | ---: | ---: | -----: |
| critical_coverage | 0.7175 | 0.72 | 0.75 | 0.0 | 0.0 | 1.0000 |
| host_coverage | 0.6852 | 0.631 | 0.6458 | 0.0 | 0.125 | 1.0000 |
| service_coverage | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 0.0000 |
| facts_per_action | 3.9308 | 2.6914 | 6.8 | 0.0 | 0.2563 | 1.0000 |
| step_count | 17.94 | 23.73 | 10.0 | 1.0 | 43.0 | 1.0000 |
| steps_after_critical | nan | nan | nan | nan | nan | 0.0000 |
| exploitation_success | 1.0 | 0.99 | 1.0 | 0.0 | 0.0 | 1.0000 |
| regret_vs_oracle_steps | 7.94 | 13.73 | 0.0 | 0.0 | 33.0 | 1.0000 |
| policy_divergence_rate | 0.3539 | 0.4203 | 0.0 | 1.0 | 0.2093 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0000 |
| belief_entropy_at_stop | nan | nan | 4.0 | 3.585 | nan | 1.0000 |
| marginal_voi_at_stop | nan | nan | 0.0 | 0.0 | nan | 0.0000 |
| budget_utilisation | 1.0 | 0.8824 | 0.5333 | 0.0 | 1.0 | 1.0000 |
| total_info_gain | 69.92 | 58.29 | 68.0 | 0.0 | 11.02 | 1.0000 |
| info_gain_per_cost | 1.5538 | 1.5281 | 2.8333 | 0.0 | 0.2449 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | 1.0 | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | 1.0 | nan | nan | 0.0000 |
| unlock_latency | nan | nan | 9.0 | nan | nan | 0.8600 |
| unlock_efficiency | nan | nan | 0.1 | nan | nan | 0.9000 |
| policy_divergence_rate | 0.3539 | 0.4203 | 0.0 | 1.0 | 0.2093 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0000 |
| action_entropy | 1.3733 | 1.4197 | 1.2955 | 0.0 | 0.1594 | 1.0000 |
| budget_utilisation | 1.0 | 0.8824 | 0.5333 | 0.0 | 1.0 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): critical_coverage, host_coverage, facts_per_action, step_count, exploitation_success
