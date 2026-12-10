# Strategy diff — exp05_constructs_information_dependency

Baseline episode: **human** (`ep_20261209T150251_human_s1`)

# Step alignment

- **Baseline:** human (ep_20261209T150251_human_s1)
- **Compare:** dqn (ep_20261209T150235_dqn_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('service_scan', 'dmz', None)` | yes | 0.00 |
| 2 | `('service_scan', 'corp', None)` | `('service_scan', 'corp', None)` | yes | 0.00 |
| 3 | `('service_scan', 'ops', None)` | `('service_scan', 'ops', None)` | yes | 0.00 |
| 4 | `('pivot', None, 'bastion01')` | `('pivot', None, 'bastion01')` | yes | 0.00 |
| 5 | `('service_scan', 'secure', None)` | `('service_scan', 'secure', None)` | yes | 1.00 |
| 6 | `('stop', None, None)` | `('host_discovery', 'corp', None)` | **no** | 1.00 |
| 7 | `?` | `('service_scan', 'secure', None)` | **no** | 1.00 |
| 8 | `?` | `('stop', None, None)` | **no** | 1.00 |

First divergence at step 6.
Action match rate: 0.625.


# Step alignment

- **Baseline:** human (ep_20261209T150251_human_s1)
- **Compare:** heuristic (ep_20261209T150202_heuristic_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 2 | `('service_scan', 'corp', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 3 | `('service_scan', 'ops', None)` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 4 | `('pivot', None, 'bastion01')` | `('service_scan', 'corp', None)` | **no** | 0.00 |
| 5 | `('service_scan', 'secure', None)` | `('service_scan', 'corp', None)` | **no** | 0.00 |
| 6 | `('stop', None, None)` | `('host_discovery', 'ops', None)` | **no** | 0.00 |
| 7 | `?` | `('service_scan', 'ops', None)` | **no** | 0.00 |
| 8 | `?` | `('pivot', None, 'bastion01')` | **no** | 0.00 |
| 9 | `?` | `('service_scan', 'ops', None)` | **no** | 0.00 |
| 10 | `?` | `('host_discovery', 'secure', None)` | **no** | 1.00 |
| 11 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 12 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 13 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 14 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 15 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 16 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 17 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 18 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |
| 19 | `?` | `('host_discovery', 'ops', None)` | **no** | 1.00 |

First divergence at step 1.
Action match rate: 0.0.


# Step alignment

- **Baseline:** human (ep_20261209T150251_human_s1)
- **Compare:** no_recon (ep_20261209T150154_no_recon_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('stop', None, None)` | **no** | 0.00 |
| 2 | `('service_scan', 'corp', None)` | `?` | **no** | 0.00 |
| 3 | `('service_scan', 'ops', None)` | `?` | **no** | 0.00 |
| 4 | `('pivot', None, 'bastion01')` | `?` | **no** | 0.00 |
| 5 | `('service_scan', 'secure', None)` | `?` | **no** | 0.00 |
| 6 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.0.


# Step alignment

- **Baseline:** human (ep_20261209T150251_human_s1)
- **Compare:** q_learning (ep_20261209T150216_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('service_scan', 'dmz', None)` | yes | 0.00 |
| 2 | `('service_scan', 'corp', None)` | `('service_scan', 'corp', None)` | yes | 0.00 |
| 3 | `('service_scan', 'ops', None)` | `('subnet_discovery', 'ops', None)` | **no** | 0.00 |
| 4 | `('pivot', None, 'bastion01')` | `('service_scan', 'ops', None)` | **no** | 0.00 |
| 5 | `('service_scan', 'secure', None)` | `('host_discovery', 'ops', None)` | **no** | 0.00 |
| 6 | `('stop', None, None)` | `('pivot', None, 'bastion01')` | **no** | 0.00 |
| 7 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 8 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 9 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 10 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 11 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 12 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 13 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 14 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 15 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 16 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 17 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 18 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 19 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 20 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 21 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |
| 22 | `?` | `('host_discovery', 'corp', None)` | **no** | 0.00 |

First divergence at step 3.
Action match rate: 0.0909.

