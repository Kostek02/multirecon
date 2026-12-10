# Q-learning postmortem: ep_20261209T145959_q_learning_s68

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 76.7428 | 35.8781 | 40.8647 | — |
| 2 | `host_discovery(dmz)` | 3.7433 | — | 3.7433 | yes |
| 3 | `pivot(jump01)` | 6.27 | 0.0388 | 6.2312 | yes |
| 4 | `host_discovery(internal)` | None | — | 0.0 | yes |
| 5 | `subnet_discovery(internal)` | 4.738 | — | 4.738 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
