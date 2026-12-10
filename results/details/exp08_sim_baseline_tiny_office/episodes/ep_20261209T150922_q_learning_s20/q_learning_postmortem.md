# Q-learning postmortem: ep_20261209T150922_q_learning_s20

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `pivot(jump01)` | 39.1262 | — | 39.1262 | — |
| 3 | `subnet_discovery(internal)` | 13.1341 | 2.28 | 10.8541 | yes |
| 4 | `host_discovery(internal)` | 3.2846 | 1.2 | 2.0846 | yes |
| 5 | `service_scan(dmz)` | 1.2 | — | 1.2 | — |
| 6 | `service_scan(internal)` | None | — | 0.0 | — |
| 7 | `service_scan(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `host_discovery(internal)` | None | — | 0.0 | — |
| 10 | `host_discovery(internal)` | 1.4 | — | 1.4 | — |
| 11 | `service_scan(internal)` | None | — | 0.0 | — |
| 12 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
