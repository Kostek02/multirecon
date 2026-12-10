# Strategy diff — exp08_sim_baseline_small_office

Baseline episode: **heuristic** (`ep_20261209T151104_heuristic_s1`)

# Step alignment

- **Baseline:** heuristic (ep_20261209T151104_heuristic_s1)
- **Compare:** dqn (ep_20261209T151128_dqn_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `('service_scan', 'user_lan', None)` | **no** | 0.00 |
| 4 | `('host_discovery', 'user_lan', None)` | `('pivot', None, 'files01')` | **no** | 0.00 |
| 5 | `('service_scan', 'user_lan', None)` | `('service_scan', 'server_lan', None)` | **no** | 1.00 |
| 6 | `('pivot', None, 'files01')` | `('stop', None, None)` | **no** | 1.00 |
| 7 | `('host_discovery', 'server_lan', None)` | `?` | **no** | 0.00 |
| 8 | `('service_scan', 'server_lan', None)` | `?` | **no** | 0.00 |
| 9 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.1111.


# Step alignment

- **Baseline:** heuristic (ep_20261209T151104_heuristic_s1)
- **Compare:** q_learning (ep_20261209T151113_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `('service_scan', 'user_lan', None)` | **no** | 0.00 |
| 4 | `('host_discovery', 'user_lan', None)` | `('pivot', None, 'files01')` | **no** | 0.00 |
| 5 | `('service_scan', 'user_lan', None)` | `('host_discovery', 'server_lan', None)` | **no** | 1.00 |
| 6 | `('pivot', None, 'files01')` | `('service_scan', 'server_lan', None)` | **no** | 1.00 |
| 7 | `('host_discovery', 'server_lan', None)` | `('stop', None, None)` | **no** | 1.00 |
| 8 | `('service_scan', 'server_lan', None)` | `?` | **no** | 0.00 |
| 9 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.1111.

