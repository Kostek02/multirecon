# Q-learning postmortem: ep_20261209T150517_q_learning_s2

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 3 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 4 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 5 | `pivot(jump01)` | 64.6681 | 4.6308 | 60.0373 | yes |
| 6 | `host_discovery(corp)` | 43.8447 | 7.6085 | 36.2363 | yes |
| 7 | `host_discovery(corp)` | 14.8983 | 2.1135 | 12.7848 | yes |
| 8 | `host_discovery(corp)` | 14.8983 | 2.1135 | 12.7848 | yes |
| 9 | `service_scan(corp)` | 27.8514 | 3.3 | 24.5514 | — |
| 10 | `subnet_discovery(sink)` | 22.5635 | 1.2825 | 21.2809 | — |
| 11 | `pivot(bridge01)` | 39.3873 | 1.7877 | 37.5996 | — |
| 12 | `host_discovery(ops)` | 37.2915 | — | 37.2915 | — |
| 13 | `pivot(relay01)` | 32.7295 | — | 32.7295 | — |

First suboptimal action vs oracle at step 2.
