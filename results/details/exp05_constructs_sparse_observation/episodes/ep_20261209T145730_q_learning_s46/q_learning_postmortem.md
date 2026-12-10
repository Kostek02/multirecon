# Q-learning postmortem: ep_20261209T145730_q_learning_s46

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 23.3681 | 3.8256 | 19.5426 | yes |
| 3 | `service_scan(dmz)` | 5.8399 | 1.1135 | 4.7264 | yes |
| 4 | `subnet_discovery(dmz)` | 4.9274 | — | 4.9274 | yes |
| 5 | `host_discovery(dmz)` | 0.9 | — | 0.9 | — |
| 6 | `pivot(jump01)` | 3.3 | — | 3.3 | — |
| 7 | `host_discovery(internal)` | 0.9 | — | 0.9 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
