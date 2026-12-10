# Q-learning postmortem: ep_20261209T145733_q_learning_s72

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `subnet_discovery(dmz)` | 13.4063 | 8.2119 | 5.1944 | yes |
| 3 | `host_discovery(dmz)` | 2.6833 | — | 2.6833 | yes |
| 4 | `subnet_discovery(dmz)` | 0.77 | — | 0.77 | yes |
| 5 | `pivot(jump01)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `service_scan(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
