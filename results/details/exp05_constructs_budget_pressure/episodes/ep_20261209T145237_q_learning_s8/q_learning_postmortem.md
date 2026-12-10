# Q-learning postmortem: ep_20261209T145237_q_learning_s8

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `service_scan(dmz)` | 41.103 | 3.3 | 37.803 | yes |
| 3 | `subnet_discovery(dmz)` | 1.7157 | 1.3106 | 0.4051 | yes |
| 4 | `service_scan(dmz)` | 2.2055 | — | 2.2055 | yes |
| 5 | `pivot(jump01)` | 6.27 | — | 6.27 | — |

First suboptimal action vs oracle at step 2.
