# Strategy diff — exp07_enterprise_scale

Baseline episode: **human** (`ep_20261209T151437_human_s1`)

# Step alignment

- **Baseline:** human (ep_20261209T151437_human_s1)
- **Compare:** dqn (ep_20261209T151418_dqn_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('service_scan', 'dmz', None)` | yes | 0.00 |
| 2 | `('pivot', None, 'host02')` | `('pivot', None, 'host02')` | yes | 0.00 |
| 3 | `('service_scan', 'mgmt', None)` | `('service_scan', 'vpn', None)` | **no** | 0.00 |
| 4 | `('service_scan', 'vpn', None)` | `('service_scan', 'mgmt', None)` | **no** | 0.25 |
| 5 | `('pivot', None, 'host07')` | `('pivot', None, 'host07')` | yes | 0.25 |
| 6 | `('service_scan', 'server', None)` | `('service_scan', 'user', None)` | **no** | 0.25 |
| 7 | `('service_scan', 'user', None)` | `('host_discovery', 'server', None)` | **no** | 0.50 |
| 8 | `('pivot', None, 'host24')` | `('pivot', None, 'host24')` | yes | 0.50 |
| 9 | `('service_scan', 'db', None)` | `('service_scan', 'server', None)` | **no** | 0.50 |
| 10 | `('stop', None, None)` | `('service_scan', 'db', None)` | **no** | 0.75 |
| 11 | `?` | `('service_scan', 'mgmt', None)` | **no** | 0.75 |
| 12 | `?` | `('service_scan', 'vpn', None)` | **no** | 0.75 |
| 13 | `?` | `('service_scan', 'vpn', None)` | **no** | 0.75 |
| 14 | `?` | `('service_scan', 'db', None)` | **no** | 0.75 |
| 15 | `?` | `('service_scan', 'db', None)` | **no** | 0.75 |
| 16 | `?` | `('service_scan', 'db', None)` | **no** | 0.75 |
| 17 | `?` | `('subnet_discovery', 'db', None)` | **no** | 0.75 |

First divergence at step 3.
Action match rate: 0.2353.


# Step alignment

- **Baseline:** human (ep_20261209T151437_human_s1)
- **Compare:** heuristic (ep_20261209T151335_heuristic_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'host02')` | `('pivot', None, 'host02')` | yes | 0.00 |
| 3 | `('service_scan', 'mgmt', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 4 | `('service_scan', 'vpn', None)` | `('host_discovery', 'mgmt', None)` | **no** | 0.00 |
| 5 | `('pivot', None, 'host07')` | `('service_scan', 'mgmt', None)` | **no** | 0.25 |
| 6 | `('service_scan', 'server', None)` | `('host_discovery', 'vpn', None)` | **no** | 0.25 |
| 7 | `('service_scan', 'user', None)` | `('pivot', None, 'host07')` | **no** | 0.25 |
| 8 | `('pivot', None, 'host24')` | `('service_scan', 'vpn', None)` | **no** | 0.25 |
| 9 | `('service_scan', 'db', None)` | `('service_scan', 'vpn', None)` | **no** | 0.25 |
| 10 | `('stop', None, None)` | `('service_scan', 'vpn', None)` | **no** | 0.25 |
| 11 | `?` | `('service_scan', 'vpn', None)` | **no** | 0.25 |
| 12 | `?` | `('host_discovery', 'server', None)` | **no** | 0.50 |
| 13 | `?` | `('pivot', None, 'host24')` | **no** | 0.50 |
| 14 | `?` | `('service_scan', 'server', None)` | **no** | 0.50 |
| 15 | `?` | `('host_discovery', 'db', None)` | **no** | 0.50 |
| 16 | `?` | `('host_discovery', 'user', None)` | **no** | 0.50 |
| 17 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 18 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 19 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 20 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 21 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 22 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 23 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 24 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 25 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 26 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 27 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |
| 28 | `?` | `('host_discovery', 'db', None)` | **no** | 0.75 |

First divergence at step 1.
Action match rate: 0.0357.


# Step alignment

- **Baseline:** human (ep_20261209T151437_human_s1)
- **Compare:** no_recon (ep_20261209T151324_no_recon_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('stop', None, None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'host02')` | `?` | **no** | 0.00 |
| 3 | `('service_scan', 'mgmt', None)` | `?` | **no** | 0.00 |
| 4 | `('service_scan', 'vpn', None)` | `?` | **no** | 0.00 |
| 5 | `('pivot', None, 'host07')` | `?` | **no** | 0.00 |
| 6 | `('service_scan', 'server', None)` | `?` | **no** | 0.00 |
| 7 | `('service_scan', 'user', None)` | `?` | **no** | 0.00 |
| 8 | `('pivot', None, 'host24')` | `?` | **no** | 0.00 |
| 9 | `('service_scan', 'db', None)` | `?` | **no** | 0.00 |
| 10 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.0.


# Step alignment

- **Baseline:** human (ep_20261209T151437_human_s1)
- **Compare:** q_learning (ep_20261209T151351_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('service_scan', 'dmz', None)` | `('service_scan', 'dmz', None)` | yes | 0.00 |
| 2 | `('pivot', None, 'host02')` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 3 | `('service_scan', 'mgmt', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 4 | `('service_scan', 'vpn', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 5 | `('pivot', None, 'host07')` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 6 | `('service_scan', 'server', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 7 | `('service_scan', 'user', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 8 | `('pivot', None, 'host24')` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 9 | `('service_scan', 'db', None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 10 | `('stop', None, None)` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 11 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 12 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 13 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 14 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 15 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 16 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 17 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 18 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 19 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 20 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 21 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 22 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 23 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 24 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 25 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 26 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 27 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 28 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 29 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 30 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 31 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 32 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 33 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 34 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 35 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 36 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 37 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 38 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 39 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 40 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 41 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 42 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |
| 43 | `?` | `('host_discovery', 'dmz', None)` | **no** | 0.00 |

First divergence at step 2.
Action match rate: 0.0233.

