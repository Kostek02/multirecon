# Q-learning postmortem: ep_20261209T145728_q_learning_s20

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 23.6525 | 4.3165 | 19.336 | yes |
| 3 | `host_discovery(dmz)` | 5.859 | — | 5.859 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `pivot(jump01)` | 3.3 | — | 3.3 | — |
| 6 | `service_scan(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
