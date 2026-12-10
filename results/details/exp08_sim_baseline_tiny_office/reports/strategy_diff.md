# Strategy diff — exp08_sim_baseline_tiny_office

Baseline episode: **heuristic** (`ep_20261209T150912_heuristic_s1`)

# Step alignment

- **Baseline:** heuristic (ep_20261209T150912_heuristic_s1)
- **Compare:** dqn (ep_20261209T150931_dqn_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('host_discovery', 'dmz', None)` | yes | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `('service_scan', 'internal', None)` | **no** | 1.00 |
| 4 | `('host_discovery', 'internal', None)` | `('service_scan', 'dmz', None)` | **no** | 1.00 |
| 5 | `('stop', None, None)` | `('stop', None, None)` | yes | 1.00 |

First divergence at step 3.
Action match rate: 0.6.


# Step alignment

- **Baseline:** heuristic (ep_20261209T150912_heuristic_s1)
- **Compare:** q_learning (ep_20261209T150920_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `('subnet_discovery', 'internal', None)` | **no** | 1.00 |
| 4 | `('host_discovery', 'internal', None)` | `('stop', None, None)` | **no** | 1.00 |
| 5 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.2.

