# Q-learning postmortem: ep_20261209T150719_q_learning_s15

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 135.7421 | 49.5997 | 86.1424 | — |
| 2 | `pivot(apex01)` | 55.6292 | 1.8342 | 53.7951 | yes |
| 3 | `subnet_discovery(sink)` | 40.9843 | 12.33 | 28.6543 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | yes |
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
| 18 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 19 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 20 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 21 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 22 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
