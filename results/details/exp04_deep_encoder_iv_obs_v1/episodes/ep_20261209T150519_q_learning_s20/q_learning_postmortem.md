# Q-learning postmortem: ep_20261209T150519_q_learning_s20

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 3 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 4 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 5 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 6 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 7 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 8 | `pivot(bridge01)` | 77.6258 | 9.7894 | 67.8364 | yes |
| 9 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | — |
| 10 | `pivot(relay01)` | 37.5789 | 2.28 | 35.2989 | — |
| 11 | `service_scan(dc)` | 10.5183 | 1.7792 | 8.7391 | — |

First suboptimal action vs oracle at step 2.
