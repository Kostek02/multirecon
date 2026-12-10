# Q-learning postmortem: ep_20261209T150001_q_learning_s89

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 76.7428 | 35.8781 | 40.8647 | — |
| 2 | `service_scan(dmz)` | 33.7007 | 4.971 | 28.7297 | yes |
| 3 | `host_discovery(dmz)` | 2.4312 | 1.2 | 1.2312 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `pivot(jump01)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
