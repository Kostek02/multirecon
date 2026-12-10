# Strategy diff — exp04_deep_encoder_iv_obs_v1

Baseline episode: **heuristic** (`ep_20261209T150454_heuristic_s1`)

# Step alignment

- **Baseline:** heuristic (ep_20261209T150454_heuristic_s1)
- **Compare:** dqn (ep_20261209T150529_dqn_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'apex01')` | `('pivot', None, 'apex01')` | yes | 0.00 |
| 3 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 4 | `('service_scan', 'dmz', None)` | `('service_scan', 'corp', None)` | **no** | 0.00 |
| 5 | `('host_discovery', 'corp', None)` | `('pivot', None, 'bridge01')` | **no** | 0.00 |
| 6 | `('pivot', None, 'bridge01')` | `('service_scan', 'ops', None)` | **no** | 0.00 |
| 7 | `('service_scan', 'corp', None)` | `('service_scan', 'ops', None)` | **no** | 0.00 |
| 8 | `('host_discovery', 'ops', None)` | `('pivot', None, 'relay01')` | **no** | 0.00 |
| 9 | `('pivot', None, 'relay01')` | `('subnet_discovery', 'ops', None)` | **no** | 0.00 |
| 10 | `('host_discovery', 'dc', None)` | `('subnet_discovery', 'ops', None)` | **no** | 0.00 |
| 11 | `('host_discovery', 'sink', None)` | `('subnet_discovery', 'ops', None)` | **no** | 0.00 |
| 12 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 13 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 14 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 15 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 16 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 17 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 18 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.1111.


# Step alignment

- **Baseline:** heuristic (ep_20261209T150454_heuristic_s1)
- **Compare:** q_learning (ep_20261209T150517_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'apex01')` | `('pivot', None, 'apex01')` | yes | 0.00 |
| 3 | `('pivot', None, 'jump01')` | `('service_scan', 'sink', None)` | **no** | 0.00 |
| 4 | `('service_scan', 'dmz', None)` | `('pivot', None, 'jump01')` | **no** | 0.00 |
| 5 | `('host_discovery', 'corp', None)` | `('subnet_discovery', 'corp', None)` | **no** | 0.00 |
| 6 | `('pivot', None, 'bridge01')` | `('service_scan', 'corp', None)` | **no** | 0.00 |
| 7 | `('service_scan', 'corp', None)` | `('pivot', None, 'bridge01')` | **no** | 0.00 |
| 8 | `('host_discovery', 'ops', None)` | `('host_discovery', 'ops', None)` | yes | 0.00 |
| 9 | `('pivot', None, 'relay01')` | `('pivot', None, 'relay01')` | yes | 0.00 |
| 10 | `('host_discovery', 'dc', None)` | `('host_discovery', 'dc', None)` | yes | 1.00 |
| 11 | `('host_discovery', 'sink', None)` | `('service_scan', 'dc', None)` | **no** | 1.00 |
| 12 | `('host_discovery', 'dc', None)` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 13 | `('host_discovery', 'dc', None)` | `('host_discovery', 'dmz', None)` | **no** | 1.00 |
| 14 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 15 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 16 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 17 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |
| 18 | `('host_discovery', 'dc', None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.2222.

