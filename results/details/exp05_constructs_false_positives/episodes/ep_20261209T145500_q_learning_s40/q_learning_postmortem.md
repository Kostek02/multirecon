# Q-learning postmortem: ep_20261209T145500_q_learning_s40

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `host_discovery(dmz)` | 0.51 | — | 0.51 | yes |
| 3 | `pivot(decoy01)` | None | — | 0.0 | yes |
| 4 | `pivot(jump01)` | 3.3 | — | 3.3 | yes |
| 5 | `subnet_discovery(internal)` | 2.3 | — | 2.3 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
