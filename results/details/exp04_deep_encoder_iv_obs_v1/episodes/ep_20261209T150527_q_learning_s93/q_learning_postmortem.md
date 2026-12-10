# Q-learning postmortem: ep_20261209T150527_q_learning_s93

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 117.4838 | 18.9613 | 98.5225 | yes |
| 5 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 6 | `service_scan(corp)` | 41.961 | 9.1586 | 32.8024 | yes |
| 7 | `pivot(bridge01)` | 12.1472 | — | 12.1472 | yes |
| 8 | `host_discovery(ops)` | 7.7812 | 0.919 | 6.8622 | yes |
| 9 | `host_discovery(corp)` | None | — | 0.0 | — |
| 10 | `host_discovery(corp)` | None | — | 0.0 | — |
| 11 | `host_discovery(ops)` | 0.2359 | — | 0.2359 | — |
| 12 | `pivot(relay01)` | 6.27 | — | 6.27 | — |
| 13 | `host_discovery(dc)` | 0.9 | — | 0.9 | — |
| 14 | `host_discovery(dc)` | 0.9 | — | 0.9 | — |
| 15 | `host_discovery(dc)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
