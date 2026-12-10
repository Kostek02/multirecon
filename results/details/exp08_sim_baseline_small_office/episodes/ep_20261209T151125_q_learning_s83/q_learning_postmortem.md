# Q-learning postmortem: ep_20261209T151125_q_learning_s83

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `pivot(jump01)` | 49.5049 | 6.4717 | 43.0333 | — |
| 3 | `service_scan(user_lan)` | 36.879 | 0.8 | 36.079 | — |
| 4 | `host_discovery(dmz)` | 12.5901 | — | 12.5901 | yes |
| 5 | `pivot(files01)` | 19.7734 | — | 19.7734 | yes |
| 6 | `host_discovery(server_lan)` | 4.2702 | — | 4.2702 | yes |
| 7 | `service_scan(dmz)` | 0.542 | — | 0.542 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 12 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 13 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 14 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 15 | `service_scan(dmz)` | None | — | 0.0 | — |
| 16 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 17 | `service_scan(dmz)` | None | — | 0.0 | — |
| 18 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 19 | `service_scan(server_lan)` | 0.38 | — | 0.38 | — |
| 20 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 21 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 22 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 23 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 24 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 25 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 26 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 4.
