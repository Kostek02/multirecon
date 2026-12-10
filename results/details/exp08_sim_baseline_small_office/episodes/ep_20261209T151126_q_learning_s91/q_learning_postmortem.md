# Q-learning postmortem: ep_20261209T151126_q_learning_s91

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `service_scan(dmz)` | 36.5411 | 6.5179 | 30.0232 | yes |
| 3 | `pivot(jump01)` | 82.6545 | 1.8908 | 80.7637 | yes |
| 4 | `service_scan(user_lan)` | 57.8002 | 3.32 | 54.4802 | yes |
| 5 | `service_scan(user_lan)` | 2.6813 | — | 2.6813 | yes |
| 6 | `host_discovery(user_lan)` | 0.9 | — | 0.9 | yes |
| 7 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 8 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 9 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 10 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 11 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 12 | `pivot(files01)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 14 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 15 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 16 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 17 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 18 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 19 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 20 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 21 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 22 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 23 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 24 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 25 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 26 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 27 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 28 | `host_discovery(server_lan)` | None | — | 0.0 | — |
| 29 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 30 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
