# Q-learning postmortem: ep_20261209T145735_q_learning_s97

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `subnet_discovery(dmz)` | 14.4946 | 3.3 | 11.1946 | yes |
| 3 | `pivot(jump01)` | 24.923 | — | 24.923 | yes |
| 4 | `service_scan(dmz)` | 9.64 | 0.8 | 8.84 | yes |
| 5 | `host_discovery(dmz)` | 2.6815 | — | 2.6815 | — |
| 6 | `subnet_discovery(internal)` | 1.3252 | — | 1.3252 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
