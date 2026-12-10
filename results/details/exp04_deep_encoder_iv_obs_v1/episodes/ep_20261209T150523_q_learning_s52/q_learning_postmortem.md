# Q-learning postmortem: ep_20261209T150523_q_learning_s52

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 132.0692 | 3.3 | 128.7692 | yes |
| 3 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 4 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 5 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 6 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 7 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 8 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 9 | `pivot(bridge01)` | 77.6258 | 9.7894 | 67.8364 | — |
| 10 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | — |
| 11 | `pivot(relay01)` | 37.5789 | — | 37.5789 | — |

First suboptimal action vs oracle at step 2.
