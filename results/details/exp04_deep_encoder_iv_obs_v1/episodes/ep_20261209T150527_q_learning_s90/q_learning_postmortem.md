# Q-learning postmortem: ep_20261209T150527_q_learning_s90

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 117.4838 | 18.9613 | 98.5225 | yes |
| 5 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 6 | `pivot(bridge01)` | 77.6258 | 9.7894 | 67.8364 | yes |
| 7 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | yes |
| 8 | `service_scan(ops)` | 26.282 | 3.0951 | 23.1869 | yes |
| 9 | `pivot(relay01)` | 32.7295 | — | 32.7295 | — |
| 10 | `host_discovery(dc)` | 6.7078 | — | 6.7078 | — |
| 11 | `host_discovery(dc)` | 6.7078 | — | 6.7078 | — |
| 12 | `service_scan(corp)` | 0.9632 | — | 0.9632 | — |
| 13 | `host_discovery(dc)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
