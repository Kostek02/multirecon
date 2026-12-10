# Instrument validation — exp05_constructs_false_positives

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | human | no_recon | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | ---: | ---: | -----: |
| critical_coverage | 0.95 | 1.0 | 1.0 | 0.0 | 0.84 | 1.0000 |
| host_coverage | 0.968 | 0.988 | 0.8 | 0.0 | 0.842 | 1.0000 |
| service_coverage | 0.754 | 0.528 | 0.8 | 0.0 | 0.534 | 1.0000 |
| facts_per_action | 1.2126 | 0.8129 | 2.25 | 0.0 | 0.7888 | 1.0000 |
| step_count | 9.0 | 11.81 | 4.0 | 1.0 | 11.15 | 1.0000 |
| steps_after_critical | nan | 5.42 | 1.0 | nan | nan | 0.9900 |
| exploitation_success | 0.23 | 0.02 | 1.0 | 0.0 | 0.02 | 1.0000 |
| regret_vs_oracle_steps | 5.0 | 7.81 | 0.0 | 0.0 | 7.15 | 1.0000 |
| policy_divergence_rate | 0.3189 | 0.3254 | 0.0 | 1.0 | 0.2276 | 1.0000 |
| marginal_value_post_critical | 1.52 | 0.02 | 0.0 | 0.0 | 0.02 | 0.7100 |
| belief_entropy_at_stop | nan | nan | 0.0 | 2.585 | nan | 1.0000 |
| marginal_voi_at_stop | nan | nan | 0.0 | 0.0 | nan | 0.1000 |
| budget_utilisation | 0.9769 | 0.9925 | 0.5 | 0.0 | 1.0 | 1.0000 |
| total_info_gain | 10.61 | 9.55 | 9.0 | 0.0 | 8.62 | 1.0000 |
| info_gain_per_cost | 0.6804 | 0.6021 | 1.125 | 0.0 | 0.5387 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.3189 | 0.3254 | 0.0 | 1.0 | 0.2276 | 1.0000 |
| marginal_value_post_critical | 1.52 | 0.02 | 0.0 | 0.0 | 0.02 | 0.7100 |
| action_entropy | 1.5291 | 1.0689 | 1.5 | 0.0 | 1.34 | 1.0000 |
| budget_utilisation | 0.9769 | 0.9925 | 0.5 | 0.0 | 1.0 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): critical_coverage, host_coverage, service_coverage, facts_per_action, step_count
