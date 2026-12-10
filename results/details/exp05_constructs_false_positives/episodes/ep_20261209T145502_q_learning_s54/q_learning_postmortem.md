# Q-learning postmortem: ep_20261209T145502_q_learning_s54

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `pivot(decoy01)` | 35.5751 | 3.3 | 32.2751 | yes |
| 3 | `host_discovery(honeypot)` | 15.4549 | 0.8 | 14.6549 | yes |
| 4 | `pivot(jump01)` | 20.9404 | — | 20.9404 | yes |
| 5 | `host_discovery(internal)` | 1.9043 | 0.564 | 1.3403 | — |
| 6 | `host_discovery(honeypot)` | 4.0374 | — | 4.0374 | — |
| 7 | `host_discovery(honeypot)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | 1.4 | — | 1.4 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(internal)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
