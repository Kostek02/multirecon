# Q-learning postmortem: ep_20261209T145502_q_learning_s53

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `host_discovery(dmz)` | 0.51 | — | 0.51 | yes |
| 3 | `pivot(decoy01)` | None | — | 0.0 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `host_discovery(honeypot)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
