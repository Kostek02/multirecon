# Q-learning postmortem: ep_20261209T150927_q_learning_s63

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 32.2726 | 7.515 | 24.7577 | yes |
| 3 | `pivot(jump01)` | 37.8286 | 1.2075 | 36.6211 | yes |
| 4 | `host_discovery(internal)` | 11.3418 | 1.2 | 10.1418 | yes |
| 5 | `service_scan(dmz)` | 2.2766 | — | 2.2766 | — |
| 6 | `service_scan(internal)` | None | — | 0.0 | — |
| 7 | `host_discovery(internal)` | None | — | 0.0 | — |
| 8 | `service_scan(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | 0.96 | — | 0.96 | — |
| 10 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
