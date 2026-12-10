# Instrument validation — exp01_reconnaissance_foundations

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | heuristic | no_recon | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | -----: |
| critical_coverage | 1.0 | 0.0 | 0.7 | 1.0000 |
| host_coverage | 0.9825 | 0.0 | 0.8775 | 1.0000 |
| service_coverage | 0.9825 | 0.0 | 0.8125 | 1.0000 |
| facts_per_action | 1.5925 | 0.0 | 1.2818 | 1.0000 |
| step_count | 5.66 | 1.0 | 20.16 | 1.0000 |
| steps_after_critical | 1.0 | nan | nan | 0.0300 |
| exploitation_success | 1.0 | 0.0 | 0.7 | 1.0000 |
| regret_vs_oracle_steps | 1.66 | 0.0 | 16.16 | 1.0000 |
| policy_divergence_rate | 0.5688 | 1.0 | 0.2078 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.0 | 0.0 | 0.0000 |
| belief_entropy_at_stop | 0.07 | 2.585 | nan | 1.0000 |
| marginal_voi_at_stop | 0.0 | 0.0 | nan | 0.0000 |
| budget_utilisation | 0.1688 | 0.0 | 0.4446 | 1.0000 |
| total_info_gain | 8.86 | 0.0 | 7.46 | 1.0000 |
| info_gain_per_cost | 1.0964 | 0.0 | 0.8793 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.5688 | 1.0 | 0.2078 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.0 | 0.0 | 0.0000 |
| action_entropy | 1.8832 | 0.0 | 1.281 | 1.0000 |
| budget_utilisation | 0.1688 | 0.0 | 0.4446 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): critical_coverage, host_coverage, service_coverage, facts_per_action, step_count
