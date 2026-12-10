# Q-learning postmortem: ep_20261209T150528_q_learning_s97

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 5 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 6 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 7 | `host_discovery(corp)` | 34.5675 | 5.6351 | 28.9324 | yes |
| 8 | `pivot(bridge01)` | 77.6258 | 9.7894 | 67.8364 | yes |
| 9 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | — |
| 10 | `pivot(relay01)` | 37.5789 | 2.28 | 35.2989 | — |
| 11 | `service_scan(dc)` | 10.5183 | 1.7792 | 8.7391 | — |
| 12 | `subnet_discovery(dc)` | 1.7792 | 0.165 | 1.6142 | — |

First suboptimal action vs oracle at step 2.
