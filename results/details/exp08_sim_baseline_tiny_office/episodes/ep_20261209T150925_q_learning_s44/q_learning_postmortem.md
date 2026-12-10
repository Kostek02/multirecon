# Q-learning postmortem: ep_20261209T150925_q_learning_s44

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 32.2726 | 7.515 | 24.7577 | yes |
| 3 | `pivot(jump01)` | 37.8286 | 1.2075 | 36.6211 | yes |
| 4 | `host_discovery(internal)` | 11.3418 | 1.2 | 10.1418 | yes |
| 5 | `subnet_discovery(internal)` | 3.523 | — | 3.523 | — |
| 6 | `service_scan(dmz)` | 0.2 | — | 0.2 | — |
| 7 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
