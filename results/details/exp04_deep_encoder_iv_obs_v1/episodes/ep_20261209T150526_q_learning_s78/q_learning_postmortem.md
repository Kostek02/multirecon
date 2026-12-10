# Q-learning postmortem: ep_20261209T150526_q_learning_s78

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 3 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 4 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 5 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 6 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 7 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 8 | `service_scan(corp)` | 41.961 | 9.1586 | 32.8024 | yes |
| 9 | `pivot(bridge01)` | 14.2365 | — | 14.2365 | — |
| 10 | `host_discovery(ops)` | 7.3234 | — | 7.3234 | — |
| 11 | `pivot(relay01)` | 6.27 | — | 6.27 | — |

First suboptimal action vs oracle at step 2.
