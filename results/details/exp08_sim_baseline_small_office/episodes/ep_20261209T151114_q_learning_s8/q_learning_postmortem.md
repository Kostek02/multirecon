# Q-learning postmortem: ep_20261209T151114_q_learning_s8

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `pivot(jump01)` | 49.5049 | 6.4717 | 43.0333 | — |
| 3 | `service_scan(user_lan)` | 36.879 | 0.8 | 36.079 | — |
| 4 | `host_discovery(dmz)` | 12.5901 | — | 12.5901 | yes |
| 5 | `pivot(files01)` | 19.7734 | — | 19.7734 | yes |
| 6 | `host_discovery(server_lan)` | 4.2702 | — | 4.2702 | yes |
| 7 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 8 | `service_scan(dmz)` | 0.2 | — | 0.2 | — |
| 9 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 4.
