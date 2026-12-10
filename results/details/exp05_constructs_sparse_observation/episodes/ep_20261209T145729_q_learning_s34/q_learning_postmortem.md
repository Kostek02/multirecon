# Q-learning postmortem: ep_20261209T145729_q_learning_s34

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 23.6525 | 4.3165 | 19.336 | yes |
| 3 | `host_discovery(dmz)` | 1.793 | — | 1.793 | yes |
| 4 | `service_scan(dmz)` | 1.1377 | — | 1.1377 | yes |
| 5 | `pivot(jump01)` | 6.3697 | — | 6.3697 | — |
| 6 | `service_scan(internal)` | None | — | 0.0 | — |
| 7 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
