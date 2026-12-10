# Q-learning postmortem: ep_20261209T145504_q_learning_s80

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `host_discovery(dmz)` | 26.3216 | 3.3 | 23.0216 | yes |
| 3 | `host_discovery(dmz)` | 3.654 | — | 3.654 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `pivot(decoy01)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 12 | `host_discovery(honeypot)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
