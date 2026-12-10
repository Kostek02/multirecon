# Q-learning postmortem: ep_20261209T150520_q_learning_s26

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 64.6681 | 4.6308 | 60.0373 | yes |
| 5 | `host_discovery(corp)` | 43.8447 | 7.6085 | 36.2363 | yes |
| 6 | `host_discovery(corp)` | 16.3522 | — | 16.3522 | yes |
| 7 | `host_discovery(corp)` | 14.8983 | 2.1135 | 12.7848 | yes |
| 8 | `service_scan(corp)` | 27.8514 | 3.3 | 24.5514 | yes |
| 9 | `host_discovery(sink)` | 7.4725 | 3.3 | 4.1725 | — |
| 10 | `pivot(bridge01)` | 17.0988 | — | 17.0988 | — |
| 11 | `host_discovery(ops)` | 14.4602 | — | 14.4602 | — |
| 12 | `host_discovery(ops)` | 8.9288 | — | 8.9288 | — |
| 13 | `host_discovery(ops)` | 8.9288 | — | 8.9288 | — |
| 14 | `pivot(relay01)` | 26.8026 | — | 26.8026 | — |
| 15 | `host_discovery(dc)` | 6.05 | 0.1436 | 5.9064 | — |
| 16 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
