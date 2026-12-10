# Q-learning postmortem: ep_20261209T150519_q_learning_s22

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 3 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 4 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 5 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 6 | `pivot(jump01)` | 64.6681 | 4.6308 | 60.0373 | yes |
| 7 | `host_discovery(corp)` | 43.8447 | 7.6085 | 36.2363 | yes |
| 8 | `host_discovery(corp)` | 16.3522 | — | 16.3522 | yes |
| 9 | `service_scan(corp)` | 27.8514 | 3.3 | 24.5514 | — |
| 10 | `host_discovery(sink)` | 7.4725 | 3.3 | 4.1725 | — |
| 11 | `pivot(bridge01)` | 17.0988 | — | 17.0988 | — |
| 12 | `host_discovery(ops)` | 14.4602 | — | 14.4602 | — |
| 13 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
