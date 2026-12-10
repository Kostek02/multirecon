# Q-learning postmortem: ep_20261209T145728_q_learning_s15

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 20.1095 | 1.6396 | 18.4699 | yes |
| 3 | `service_scan(dmz)` | 5.8399 | 1.1135 | 4.7264 | yes |
| 4 | `subnet_discovery(dmz)` | 4.9274 | — | 4.9274 | yes |
| 5 | `pivot(jump01)` | 9.0285 | — | 9.0285 | — |
| 6 | `host_discovery(internal)` | 1.71 | — | 1.71 | — |
| 7 | `host_discovery(internal)` | 0.9 | — | 0.9 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
