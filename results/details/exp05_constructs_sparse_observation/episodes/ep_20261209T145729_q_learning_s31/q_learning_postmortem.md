# Q-learning postmortem: ep_20261209T145729_q_learning_s31

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 23.6525 | 4.3165 | 19.336 | yes |
| 3 | `service_scan(dmz)` | 5.8399 | 1.1135 | 4.7264 | yes |
| 4 | `pivot(jump01)` | 12.1757 | — | 12.1757 | yes |
| 5 | `host_discovery(internal)` | 4.1733 | — | 4.1733 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
