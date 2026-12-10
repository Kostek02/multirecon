# Q-learning postmortem: ep_20261209T150523_q_learning_s53

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 61.4813 | 7.9647 | 53.5166 | yes |
| 3 | `service_scan(dmz)` | 61.4813 | 7.9647 | 53.5166 | yes |
| 4 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 5 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 6 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 7 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 8 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 9 | `pivot(bridge01)` | 66.9914 | 34.5675 | 32.4239 | — |
| 10 | `host_discovery(corp)` | 49.4973 | 7.6811 | 41.8162 | — |
| 11 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | — |
| 12 | `stop` | None | -0.0419 | 0.0419 | — |

First suboptimal action vs oracle at step 2.
