# Q-learning postmortem: ep_20261209T145728_q_learning_s24

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `subnet_discovery(dmz)` | 14.4946 | 3.3 | 11.1946 | yes |
| 3 | `pivot(jump01)` | 13.7558 | 0.7 | 13.0558 | yes |
| 4 | `host_discovery(internal)` | 2.1231 | — | 2.1231 | yes |
| 5 | `host_discovery(internal)` | 3.0951 | — | 3.0951 | — |
| 6 | `service_scan(internal)` | 3.252 | — | 3.252 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
