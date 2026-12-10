# Q-learning postmortem: ep_20261209T145733_q_learning_s77

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `pivot(jump01)` | 37.1497 | 1.8404 | 35.3093 | — |
| 3 | `service_scan(internal)` | 5.3644 | 1.0977 | 4.2668 | — |
| 4 | `host_discovery(dmz)` | 5.9063 | 0.8 | 5.1063 | yes |
| 5 | `host_discovery(internal)` | None | — | 0.0 | — |
| 6 | `host_discovery(internal)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 4.
