# Strategy diff — exp01_reconnaissance_foundations

Baseline episode: **heuristic** (`ep_20261209T144402_heuristic_s1`)

# Step alignment

- **Baseline:** heuristic (ep_20261209T144402_heuristic_s1)
- **Compare:** no_recon (ep_20261209T144354_no_recon_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('stop', None, None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `?` | **no** | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `?` | **no** | 0.00 |
| 4 | `('host_discovery', 'internal', None)` | `?` | **no** | 0.00 |
| 5 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.0.


# Step alignment

- **Baseline:** heuristic (ep_20261209T144402_heuristic_s1)
- **Compare:** q_learning (ep_20261209T144409_q_learning_s1)

| Step | Baseline action | Compare action | Match | Critical (compare) |
| ---- | --------------- | -------------- | ----- | ------------------ |
| 1 | `('host_discovery', 'dmz', None)` | `('service_scan', 'dmz', None)` | **no** | 0.00 |
| 2 | `('pivot', None, 'jump01')` | `('pivot', None, 'jump01')` | yes | 0.00 |
| 3 | `('service_scan', 'dmz', None)` | `('host_discovery', 'internal', None)` | **no** | 1.00 |
| 4 | `('host_discovery', 'internal', None)` | `('stop', None, None)` | **no** | 1.00 |
| 5 | `('stop', None, None)` | `?` | **no** | 0.00 |

First divergence at step 1.
Action match rate: 0.2.

