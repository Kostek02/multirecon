# Q-learning postmortem: ep_20261209T151126_q_learning_s88

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `service_scan(dmz)` | 66.581 | 1.5211 | 65.0598 | yes |
| 3 | `pivot(jump01)` | 82.6545 | 1.8908 | 80.7637 | yes |
| 4 | `service_scan(user_lan)` | 57.8002 | 3.32 | 54.4802 | yes |
| 5 | `pivot(files01)` | 38.9186 | — | 38.9186 | yes |
| 6 | `service_scan(server_lan)` | 8.1934 | — | 8.1934 | yes |
| 7 | `subnet_discovery(server_lan)` | 2.9269 | — | 2.9269 | — |
| 8 | `service_scan(server_lan)` | 0.819 | — | 0.819 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 11 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 12 | `service_scan(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 14 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 15 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 16 | `service_scan(dmz)` | None | — | 0.0 | — |
| 17 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 18 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 19 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 20 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 21 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 22 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 23 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
