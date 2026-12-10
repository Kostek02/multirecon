# Q-learning postmortem: ep_20261209T145729_q_learning_s28

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 20.1095 | 1.6396 | 18.4699 | yes |
| 3 | `pivot(jump01)` | 33.5469 | 0.3849 | 33.1619 | yes |
| 4 | `service_scan(internal)` | 4.6947 | 0.8 | 3.8947 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `host_discovery(internal)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
