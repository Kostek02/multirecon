# Q-learning postmortem: ep_20261209T151119_q_learning_s44

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `service_scan(dmz)` | 66.581 | 1.5211 | 65.0598 | yes |
| 3 | `service_scan(dmz)` | 1.1911 | — | 1.1911 | yes |
| 4 | `service_scan(dmz)` | 2.28 | — | 2.28 | yes |
| 5 | `pivot(jump01)` | None | — | 0.0 | yes |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 7 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `service_scan(user_lan)` | 1.5135 | — | 1.5135 | — |
| 11 | `pivot(files01)` | 6.27 | — | 6.27 | — |
| 12 | `host_discovery(server_lan)` | 2.458 | — | 2.458 | — |
| 13 | `service_scan(server_lan)` | 2.28 | — | 2.28 | — |
| 14 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
