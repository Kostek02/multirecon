# Q-learning postmortem: ep_20261209T150523_q_learning_s51

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 5 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 6 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 7 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 8 | `service_scan(corp)` | 41.961 | 9.1586 | 32.8024 | yes |
| 9 | `pivot(bridge01)` | 12.1472 | — | 12.1472 | — |
| 10 | `host_discovery(ops)` | 7.7812 | 0.919 | 6.8622 | — |
| 11 | `host_discovery(ops)` | 7.3234 | — | 7.3234 | — |
| 12 | `host_discovery(ops)` | 0.2359 | — | 0.2359 | — |

First suboptimal action vs oracle at step 2.
