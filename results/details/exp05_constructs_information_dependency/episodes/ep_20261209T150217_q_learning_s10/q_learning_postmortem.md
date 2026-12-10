# Q-learning postmortem: ep_20261209T150217_q_learning_s10

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(corp)` | 88.0904 | 26.9974 | 61.0929 | — |
| 3 | `subnet_discovery(ops)` | 37.787 | 12.447 | 25.34 | yes |
| 4 | `host_discovery(ops)` | 6.739 | — | 6.739 | yes |
| 5 | `service_scan(ops)` | 20.4824 | — | 20.4824 | yes |
| 6 | `service_scan(ops)` | 2.0675 | — | 2.0675 | yes |
| 7 | `pivot(bastion01)` | 14.1323 | — | 14.1323 | — |
| 8 | `host_discovery(secure)` | 6.759 | — | 6.759 | — |
| 9 | `service_scan(corp)` | None | — | 0.0 | — |
| 10 | `host_discovery(corp)` | None | — | 0.0 | — |
| 11 | `host_discovery(corp)` | None | — | 0.0 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(ops)` | None | — | 0.0 | — |
| 14 | `host_discovery(secure)` | None | — | 0.0 | — |
| 15 | `service_scan(corp)` | None | — | 0.0 | — |
| 16 | `host_discovery(secure)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
