# Q-learning postmortem: ep_20261209T145955_q_learning_s25

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 76.7428 | 35.8781 | 40.8647 | — |
| 2 | `subnet_discovery(dmz)` | 29.1147 | 3.3 | 25.8147 | yes |
| 3 | `pivot(jump01)` | 33.5659 | — | 33.5659 | yes |
| 4 | `service_scan(dmz)` | 5.3963 | — | 5.3963 | yes |
| 5 | `service_scan(internal)` | 10.9272 | 1.3 | 9.6272 | — |
| 6 | `subnet_discovery(internal)` | 9.3663 | 0.2346 | 9.1317 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
