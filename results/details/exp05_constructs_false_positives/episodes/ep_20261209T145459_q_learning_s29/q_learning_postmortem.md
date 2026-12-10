# Q-learning postmortem: ep_20261209T145459_q_learning_s29

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `pivot(jump01)` | 76.2683 | 11.3776 | 64.8908 | — |
| 3 | `pivot(decoy01)` | 47.4754 | 4.467 | 43.0084 | yes |
| 4 | `subnet_discovery(internal)` | 16.6434 | 1.2 | 15.4434 | yes |
| 5 | `host_discovery(dmz)` | 0.96 | — | 0.96 | — |
| 6 | `host_discovery(honeypot)` | None | — | 0.0 | — |
| 7 | `service_scan(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
