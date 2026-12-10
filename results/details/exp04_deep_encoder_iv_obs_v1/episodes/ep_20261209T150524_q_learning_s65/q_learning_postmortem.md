# Q-learning postmortem: ep_20261209T150524_q_learning_s65

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 3 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 4 | `pivot(jump01)` | 115.4709 | 12.479 | 102.9919 | yes |
| 5 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 6 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 7 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 8 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | yes |
| 9 | `service_scan(sink)` | 94.4816 | 9.9825 | 84.4991 | — |
| 10 | `host_discovery(corp)` | 24.1013 | 8.7123 | 15.3891 | — |

First suboptimal action vs oracle at step 2.
