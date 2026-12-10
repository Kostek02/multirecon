# Q-learning postmortem: ep_20261209T150524_q_learning_s67

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 61.4813 | 7.9647 | 53.5166 | yes |
| 3 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 4 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 5 | `pivot(jump01)` | 64.6681 | 4.6308 | 60.0373 | yes |
| 6 | `host_discovery(corp)` | 43.8447 | 7.6085 | 36.2363 | yes |
| 7 | `host_discovery(corp)` | 14.8983 | 2.1135 | 12.7848 | yes |
| 8 | `service_scan(corp)` | 27.8514 | 3.3 | 24.5514 | yes |
| 9 | `service_scan(corp)` | 27.8514 | 3.3 | 24.5514 | — |
| 10 | `host_discovery(sink)` | 7.4725 | 3.3 | 4.1725 | — |
| 11 | `pivot(bridge01)` | 6.5536 | 0.6226 | 5.931 | — |
| 12 | `host_discovery(ops)` | 4.7675 | — | 4.7675 | — |
| 13 | `host_discovery(sink)` | 3.2463 | — | 3.2463 | — |

First suboptimal action vs oracle at step 2.
