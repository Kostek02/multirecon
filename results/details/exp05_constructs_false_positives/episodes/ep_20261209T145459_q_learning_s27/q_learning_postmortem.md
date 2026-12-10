# Q-learning postmortem: ep_20261209T145459_q_learning_s27

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `pivot(decoy01)` | 41.664 | 2.7512 | 38.9128 | yes |
| 3 | `service_scan(dmz)` | 25.1198 | 0.51 | 24.6098 | yes |
| 4 | `pivot(jump01)` | 37.1585 | 1.4855 | 35.673 | yes |
| 5 | `host_discovery(honeypot)` | 11.418 | 1.2 | 10.218 | — |
| 6 | `subnet_discovery(internal)` | 5.7965 | — | 5.7965 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
