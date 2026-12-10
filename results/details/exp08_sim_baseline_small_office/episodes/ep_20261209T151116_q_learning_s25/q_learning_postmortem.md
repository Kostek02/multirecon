# Q-learning postmortem: ep_20261209T151116_q_learning_s25

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `host_discovery(dmz)` | 3.249 | — | 3.249 | yes |
| 3 | `host_discovery(dmz)` | 0.9 | — | 0.9 | yes |
| 4 | `pivot(jump01)` | 3.3 | — | 3.3 | yes |
| 5 | `subnet_discovery(user_lan)` | 2.8 | — | 2.8 | yes |
| 6 | `host_discovery(user_lan)` | None | — | 0.0 | yes |
| 7 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 8 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 9 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 10 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 11 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 12 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 13 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 14 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 15 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 16 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 17 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 18 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 19 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 20 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 21 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 22 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 23 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 24 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 25 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 26 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 27 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 28 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 29 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 30 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 31 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 32 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 33 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 34 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 35 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 36 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
