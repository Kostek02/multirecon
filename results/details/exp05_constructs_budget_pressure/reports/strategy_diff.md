# Strategy diff — exp05_constructs_budget_pressure

Baseline episode: **human** (`ep_20261209T145256_human_s1`)

# Step alignment

- **Baseline:** human (ep_20261209T145256_human_s1)
- **Compare:** dqn (ep_20261209T145246_dqn_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('service_scan', 'dmz', None)` | yes | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'internal', None)` | `('service_scan', 'internal', None)` | yes | 1.00 |
| 4 | `('stop', None, None)` | `('stop', None, None)` | yes | 1.00 |

First divergence at step None.
Action match rate: 1.0.


# Step alignment

- **Baseline:** human (ep_20261209T145256_human_s1)
- **Compare:** heuristic (ep_20261209T145228_heuristic_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 3 | `('service_scan', 'internal', None)` | `('pivot', None, 'jump01')` | **no** | 0.00 |
| 4 | `('stop', None, None)` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 5 | `?` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 6 | `?` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 7 | `?` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 8 | `?` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 9 | `?` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 10 | `?` | `('host_discovery', 'internal', None)` | **no** | 1.00 |

First divergence at step 1.
Action match rate: 0.0.


# Step alignment

- **Baseline:** human (ep_20261209T145256_human_s1)
- **Compare:** no_recon (ep_20261209T145221_no_recon_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('stop', None, None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `?` | **no** | 0.00 |
| 3 | `('service_scan', 'internal', None)` | `?` | **no** | 0.00 |
| 4 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.0.


# Step alignment

- **Baseline:** human (ep_20261209T145256_human_s1)
- **Compare:** q_learning (ep_20261209T145236_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('service_scan', 'dmz', None)` | yes | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'internal', None)` | `('service_scan', 'internal', None)` | yes | 1.00 |
| 4 | `('stop', None, None)` | `('stop', None, None)` | yes | 1.00 |

First divergence at step None.
Action match rate: 1.0.

