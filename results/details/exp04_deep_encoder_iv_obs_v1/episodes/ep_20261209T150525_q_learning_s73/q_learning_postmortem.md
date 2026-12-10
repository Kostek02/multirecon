# Q-learning postmortem: ep_20261209T150525_q_learning_s73

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 117.4838 | 18.9613 | 98.5225 | yes |
| 5 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 6 | `service_scan(corp)` | 11.49 | — | 11.49 | yes |
| 7 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | yes |
| 8 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | yes |
| 9 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 10 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 11 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 12 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 13 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 14 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 15 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 16 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |
| 17 | `host_discovery(sink)` | 5.1706 | — | 5.1706 | — |

First suboptimal action vs oracle at step 2.
