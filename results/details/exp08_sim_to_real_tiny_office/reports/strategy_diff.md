# Strategy diff — exp08_sim_to_real_tiny_office

Baseline episode: **heuristic** (`ep_20261209T153049_heuristic_s1`)

# Step alignment

- **Baseline:** heuristic (ep_20261209T153049_heuristic_s1)
- **Compare:** dqn (ep_20261209T180125_dqn_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('host_discovery', 'dmz', None)` | yes | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 4 | `('host_discovery', 'internal', None)` | `('service_scan', 'dmz', None)` | **no** | 1.00 |
| 5 | `('service_scan', 'internal', None)` | `('subnet_discovery', 'internal', None)` | **no** | 1.00 |
| 6 | `('stop', None, None)` | `('subnet_discovery', 'internal', None)` | **no** | 1.00 |
| 7 | `?` | `('subnet_discovery', 'internal', None)` | **no** | 1.00 |
| 8 | `?` | `('subnet_discovery', 'internal', None)` | **no** | 1.00 |
| 9 | `?` | `('stop', None, None)` | **no** | 1.00 |

First divergence at step 3.
Action match rate: 0.2222.


# Step alignment

- **Baseline:** heuristic (ep_20261209T153049_heuristic_s1)
- **Compare:** q_learning (ep_20261209T154708_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `('subnet_discovery', 'internal', None)` | **no** | 1.00 |
| 4 | `('host_discovery', 'internal', None)` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 5 | `('service_scan', 'internal', None)` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 6 | `('stop', None, None)` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 7 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 8 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 9 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 10 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 11 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 12 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 13 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 14 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 15 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 16 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 17 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 18 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 19 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 20 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 21 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 22 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 23 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 24 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 25 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 26 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 27 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 28 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 29 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 30 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 31 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 32 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 33 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 34 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 35 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 36 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 37 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 38 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 39 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 40 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 41 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 42 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 43 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 44 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 45 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 46 | `?` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |

First divergence at step 1.
Action match rate: 0.0217.

