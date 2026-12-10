# Q-learning postmortem: ep_20261209T150527_q_learning_s89

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 61.4813 | 7.9647 | 53.5166 | yes |
| 3 | `service_scan(dmz)` | 132.0692 | 3.3 | 128.7692 | yes |
| 4 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 5 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 6 | `pivot(jump01)` | 64.6681 | 4.6308 | 60.0373 | yes |
| 7 | `host_discovery(corp)` | 43.8447 | 7.6085 | 36.2363 | yes |
| 8 | `service_scan(corp)` | 27.8514 | 3.3 | 24.5514 | yes |
| 9 | `host_discovery(sink)` | 1.9 | — | 1.9 | — |
| 10 | `pivot(bridge01)` | 3.3 | — | 3.3 | — |
| 11 | `host_discovery(corp)` | None | — | 0.0 | — |
| 12 | `host_discovery(corp)` | None | — | 0.0 | — |
| 13 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
