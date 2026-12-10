# Q-learning postmortem: ep_20261209T151117_q_learning_s31

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `host_discovery(dmz)` | 11.2946 | 1.8 | 9.4946 | yes |
| 3 | `service_scan(dmz)` | 2.5454 | — | 2.5454 | yes |
| 4 | `pivot(jump01)` | 18.0793 | — | 18.0793 | yes |
| 5 | `host_discovery(user_lan)` | 14.2091 | 4.4162 | 9.793 | yes |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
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
| 33 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 34 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 35 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
