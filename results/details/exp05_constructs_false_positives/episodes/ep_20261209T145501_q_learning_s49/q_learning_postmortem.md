# Q-learning postmortem: ep_20261209T145501_q_learning_s49

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `pivot(decoy01)` | 35.6718 | 1.6432 | 34.0286 | yes |
| 3 | `subnet_discovery(honeypot)` | 15.5362 | — | 15.5362 | yes |
| 4 | `pivot(jump01)` | 24.5837 | — | 24.5837 | yes |
| 5 | `host_discovery(internal)` | 5.4961 | 2.7 | 2.7961 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
