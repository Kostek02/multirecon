# Q-learning postmortem: ep_20261209T151122_q_learning_s63

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `service_scan(dmz)` | 66.581 | 1.5211 | 65.0598 | yes |
| 3 | `pivot(jump01)` | 82.6545 | 1.8908 | 80.7637 | yes |
| 4 | `service_scan(user_lan)` | 57.8002 | 3.32 | 54.4802 | yes |
| 5 | `host_discovery(user_lan)` | 4.4469 | — | 4.4469 | yes |
| 6 | `pivot(files01)` | 9.3063 | — | 9.3063 | yes |
| 7 | `service_scan(user_lan)` | 3.8307 | — | 3.8307 | — |
| 8 | `subnet_discovery(server_lan)` | 4.1372 | — | 4.1372 | — |
| 9 | `service_scan(server_lan)` | 4.9141 | — | 4.9141 | — |
| 10 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
