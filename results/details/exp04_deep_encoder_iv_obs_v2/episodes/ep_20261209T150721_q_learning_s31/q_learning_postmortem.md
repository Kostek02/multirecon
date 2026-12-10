# Q-learning postmortem: ep_20261209T150721_q_learning_s31

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 135.7421 | 49.5997 | 86.1424 | — |
| 2 | `host_discovery(dmz)` | 8.949 | — | 8.949 | yes |
| 3 | `pivot(apex01)` | 3.3 | 1.4317 | 1.8683 | yes |
| 4 | `pivot(jump01)` | 3.3 | — | 3.3 | yes |
| 5 | `subnet_discovery(sink)` | 4.8 | — | 4.8 | yes |
| 6 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 7 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 8 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 9 | `host_discovery(corp)` | None | — | 0.0 | — |
| 10 | `host_discovery(corp)` | None | — | 0.0 | — |
| 11 | `host_discovery(corp)` | None | — | 0.0 | — |
| 12 | `host_discovery(corp)` | None | — | 0.0 | — |
| 13 | `host_discovery(corp)` | None | — | 0.0 | — |
| 14 | `host_discovery(corp)` | None | — | 0.0 | — |
| 15 | `host_discovery(corp)` | None | — | 0.0 | — |
| 16 | `host_discovery(corp)` | None | — | 0.0 | — |
| 17 | `host_discovery(corp)` | None | — | 0.0 | — |
| 18 | `host_discovery(corp)` | None | — | 0.0 | — |
| 19 | `host_discovery(corp)` | None | — | 0.0 | — |
| 20 | `host_discovery(corp)` | None | — | 0.0 | — |
| 21 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
