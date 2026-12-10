# Q-learning postmortem: ep_20261209T150528_q_learning_s100

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 64.6681 | 4.6308 | 60.0373 | yes |
| 5 | `host_discovery(corp)` | 43.8447 | 7.6085 | 36.2363 | yes |
| 6 | `service_scan(corp)` | 27.8514 | 3.3 | 24.5514 | yes |
| 7 | `host_discovery(sink)` | 1.9 | — | 1.9 | yes |
| 8 | `pivot(bridge01)` | 3.3 | — | 3.3 | yes |
| 9 | `host_discovery(corp)` | None | — | 0.0 | — |
| 10 | `host_discovery(corp)` | None | — | 0.0 | — |
| 11 | `host_discovery(corp)` | None | — | 0.0 | — |
| 12 | `host_discovery(corp)` | None | — | 0.0 | — |
| 13 | `host_discovery(corp)` | None | — | 0.0 | — |
| 14 | `host_discovery(corp)` | None | — | 0.0 | — |
| 15 | `host_discovery(corp)` | None | — | 0.0 | — |
| 16 | `host_discovery(corp)` | None | — | 0.0 | — |
| 17 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
