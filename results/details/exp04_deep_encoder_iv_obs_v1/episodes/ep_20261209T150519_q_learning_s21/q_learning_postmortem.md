# Q-learning postmortem: ep_20261209T150519_q_learning_s21

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 117.4838 | 18.9613 | 98.5225 | yes |
| 5 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 6 | `service_scan(corp)` | 41.961 | 9.1586 | 32.8024 | yes |
| 7 | `pivot(bridge01)` | 14.2365 | — | 14.2365 | yes |
| 8 | `host_discovery(ops)` | 7.3234 | — | 7.3234 | yes |
| 9 | `host_discovery(ops)` | 0.2359 | — | 0.2359 | — |
| 10 | `pivot(relay01)` | 6.27 | — | 6.27 | — |
| 11 | `host_discovery(dc)` | 0.9 | — | 0.9 | — |
| 12 | `host_discovery(dc)` | None | — | 0.0 | — |
| 13 | `host_discovery(dc)` | None | — | 0.0 | — |
| 14 | `host_discovery(dc)` | None | — | 0.0 | — |
| 15 | `host_discovery(dc)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
