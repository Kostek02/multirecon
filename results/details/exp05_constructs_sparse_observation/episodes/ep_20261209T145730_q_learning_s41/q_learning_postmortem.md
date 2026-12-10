# Q-learning postmortem: ep_20261209T145730_q_learning_s41

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `pivot(jump01)` | 37.1497 | 1.8404 | 35.3093 | — |
| 3 | `service_scan(internal)` | 5.3644 | 1.0977 | 4.2668 | — |
| 4 | `host_discovery(dmz)` | 5.9063 | 0.8 | 5.1063 | yes |
| 5 | `stop` | 0.294 | — | 0.294 | — |

First suboptimal action vs oracle at step 4.
