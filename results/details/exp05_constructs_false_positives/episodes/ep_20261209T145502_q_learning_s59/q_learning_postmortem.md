# Q-learning postmortem: ep_20261209T145502_q_learning_s59

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `host_discovery(dmz)` | 5.964 | — | 5.964 | yes |
| 3 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 4 | `pivot(decoy01)` | None | — | 0.0 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `pivot(jump01)` | 3.3 | — | 3.3 | — |
| 7 | `subnet_discovery(internal)` | 0.8 | — | 0.8 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
