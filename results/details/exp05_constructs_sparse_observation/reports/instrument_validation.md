# Instrument validation — exp05_constructs_sparse_observation

Metric discriminability across strategies (Cliff's δ for pairs). Descriptive only.

| Metric | dqn | heuristic | human | no_recon | q_learning | max |δ| |
| ------ | ---: | ---: | ---: | ---: | ---: | -----: |
| critical_coverage | 0.95 | 1.0 | 0.0 | 0.0 | 0.72 | 1.0000 |
| host_coverage | 0.9025 | 0.9525 | 0.25 | 0.0 | 0.92 | 1.0000 |
| service_coverage | 0.665 | 0.5925 | 0.25 | 0.0 | 0.6325 | 1.0000 |
| facts_per_action | 0.738 | 0.6757 | 1.0 | 0.0 | 1.01 | 1.0000 |
| step_count | 10.27 | 11.04 | 2.0 | 1.0 | 8.33 | 1.0000 |
| steps_after_critical | nan | 5.22 | nan | nan | nan | 0.4035 |
| exploitation_success | 0.0 | 0.07 | 0.0 | 0.0 | 0.36 | 0.3600 |
| regret_vs_oracle_steps | 6.27 | 7.04 | 0.0 | 0.0 | 4.33 | 1.0000 |
| policy_divergence_rate | 0.274 | 0.3298 | 0.5 | 1.0 | 0.2825 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.12 | 0.0 | 0.0 | 0.18 | 0.1500 |
| belief_entropy_at_stop | nan | nan | 2.0 | 2.585 | nan | 1.0000 |
| marginal_voi_at_stop | nan | nan | 0.0 | 0.0 | nan | 0.0600 |
| budget_utilisation | 0.9819 | 0.9775 | 0.1875 | 0.0 | 0.8694 | 1.0000 |
| total_info_gain | 7.24 | 7.18 | 2.0 | 0.0 | 7.13 | 1.0000 |
| info_gain_per_cost | 0.4621 | 0.4683 | 0.6667 | 0.0 | 0.5504 | 1.0000 |
| steps_after_sufficiency | nan | nan | nan | nan | nan | 0.0000 |
| mission_sufficiency_rate | nan | nan | nan | nan | nan | 0.0000 |
| knowledge_objects_revealed | nan | nan | nan | nan | nan | 0.0000 |
| information_unlocks_fired | nan | nan | nan | nan | nan | 0.0000 |
| unlock_latency | nan | nan | nan | nan | nan | 0.0000 |
| unlock_efficiency | nan | nan | nan | nan | nan | 0.0000 |
| policy_divergence_rate | 0.274 | 0.3298 | 0.5 | 1.0 | 0.2825 | 1.0000 |
| marginal_value_post_critical | 0.0 | 0.12 | 0.0 | 0.0 | 0.18 | 0.1500 |
| action_entropy | 1.1361 | 1.0883 | 1.0 | 0.0 | 1.426 | 1.0000 |
| budget_utilisation | 0.9819 | 0.9775 | 0.1875 | 0.0 | 0.8694 | 1.0000 |

## Discrimination summary

Strong discriminators (|δ|≥0.33): critical_coverage, host_coverage, service_coverage, facts_per_action, step_count
