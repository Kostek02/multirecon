# Q-learning postmortem: ep_20261209T150527_q_learning_s88

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 3 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 4 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 5 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 14 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 15 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 16 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 17 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
