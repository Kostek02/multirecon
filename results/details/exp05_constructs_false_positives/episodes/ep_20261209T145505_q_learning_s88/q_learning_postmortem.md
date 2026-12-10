# Q-learning postmortem: ep_20261209T145505_q_learning_s88

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `pivot(decoy01)` | 41.664 | 2.7512 | 38.9128 | yes |
| 3 | `service_scan(dmz)` | 25.1198 | 0.51 | 24.6098 | yes |
| 4 | `host_discovery(honeypot)` | 3.4922 | — | 3.4922 | yes |
| 5 | `host_discovery(honeypot)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
