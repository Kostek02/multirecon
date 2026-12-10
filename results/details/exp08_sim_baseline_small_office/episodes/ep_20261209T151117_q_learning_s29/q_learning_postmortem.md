# Q-learning postmortem: ep_20261209T151117_q_learning_s29

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `pivot(jump01)` | 91.5066 | 6.665 | 84.8416 | — |
| 3 | `service_scan(user_lan)` | 63.3859 | 14.9175 | 48.4684 | — |
| 4 | `pivot(files01)` | 18.1046 | 0.63 | 17.4746 | — |
| 5 | `host_discovery(server_lan)` | 3.4713 | — | 3.4713 | yes |
| 6 | `service_scan(server_lan)` | 2.28 | — | 2.28 | yes |
| 7 | `host_discovery(user_lan)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |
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
| 28 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 29 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 30 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 31 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 32 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 5.
