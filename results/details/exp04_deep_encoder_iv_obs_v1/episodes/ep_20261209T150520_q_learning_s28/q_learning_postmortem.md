# Q-learning postmortem: ep_20261209T150520_q_learning_s28

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 117.4838 | 18.9613 | 98.5225 | yes |
| 5 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 6 | `service_scan(corp)` | 41.961 | 9.1586 | 32.8024 | yes |
| 7 | `pivot(bridge01)` | 30.7628 | 1.5019 | 29.261 | yes |
| 8 | `host_discovery(ops)` | 22.7795 | 0.3516 | 22.4279 | yes |
| 9 | `host_discovery(ops)` | 6.9143 | — | 6.9143 | — |
| 10 | `pivot(relay01)` | 19.9407 | — | 19.9407 | — |
| 11 | `host_discovery(dc)` | 4.3043 | — | 4.3043 | — |
| 12 | `service_scan(dc)` | None | — | 0.0 | — |
| 13 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
