# Q-learning postmortem: ep_20261209T150923_q_learning_s27

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 32.2726 | 7.515 | 24.7577 | yes |
| 3 | `pivot(jump01)` | 37.8286 | 1.2075 | 36.6211 | yes |
| 4 | `host_discovery(internal)` | 11.3418 | 1.2 | 10.1418 | yes |
| 5 | `subnet_discovery(internal)` | 3.523 | — | 3.523 | — |
| 6 | `host_discovery(internal)` | None | — | 0.0 | — |
| 7 | `host_discovery(internal)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `host_discovery(internal)` | None | — | 0.0 | — |
| 10 | `host_discovery(internal)` | None | — | 0.0 | — |
| 11 | `host_discovery(internal)` | None | — | 0.0 | — |
| 12 | `host_discovery(internal)` | None | — | 0.0 | — |
| 13 | `host_discovery(internal)` | None | — | 0.0 | — |
| 14 | `host_discovery(internal)` | None | — | 0.0 | — |
| 15 | `host_discovery(internal)` | None | — | 0.0 | — |
| 16 | `host_discovery(internal)` | None | — | 0.0 | — |
| 17 | `host_discovery(internal)` | None | — | 0.0 | — |
| 18 | `host_discovery(internal)` | None | — | 0.0 | — |
| 19 | `host_discovery(internal)` | None | — | 0.0 | — |
| 20 | `host_discovery(internal)` | None | — | 0.0 | — |
| 21 | `host_discovery(internal)` | None | — | 0.0 | — |
| 22 | `host_discovery(internal)` | None | — | 0.0 | — |
| 23 | `host_discovery(internal)` | None | — | 0.0 | — |
| 24 | `host_discovery(dmz)` | 1.4 | — | 1.4 | — |
| 25 | `host_discovery(internal)` | None | — | 0.0 | — |
| 26 | `host_discovery(internal)` | None | — | 0.0 | — |
| 27 | `host_discovery(internal)` | None | — | 0.0 | — |
| 28 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 29 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 30 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 31 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 32 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 33 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 34 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 35 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 36 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 37 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 38 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 39 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 40 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 41 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 42 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 43 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 44 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 45 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 46 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
