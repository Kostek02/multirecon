# Q-learning postmortem: ep_20261209T150522_q_learning_s43

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 5 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 6 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 7 | `pivot(bridge01)` | 77.6258 | 9.7894 | 67.8364 | yes |
| 8 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | yes |
| 9 | `service_scan(ops)` | 26.282 | 3.0951 | 23.1869 | — |
| 10 | `host_discovery(ops)` | 8.9288 | — | 8.9288 | — |
| 11 | `host_discovery(ops)` | 8.9288 | — | 8.9288 | — |
| 12 | `pivot(relay01)` | 26.8026 | — | 26.8026 | — |
| 13 | `host_discovery(dc)` | 6.05 | — | 6.05 | — |

First suboptimal action vs oracle at step 2.
