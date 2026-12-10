# Q-learning postmortem: ep_20261209T150523_q_learning_s50

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 3 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 4 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 5 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 6 | `pivot(jump01)` | 117.4838 | 18.9613 | 98.5225 | yes |
| 7 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 8 | `pivot(bridge01)` | 66.9914 | 34.5675 | 32.4239 | yes |
| 9 | `host_discovery(corp)` | 49.4973 | 7.6811 | 41.8162 | — |
| 10 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | — |
| 11 | `service_scan(ops)` | 26.282 | 3.0951 | 23.1869 | — |
| 12 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
