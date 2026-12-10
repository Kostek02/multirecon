# Q-learning postmortem: ep_20261209T150924_q_learning_s40

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 33.0127 | 3.8805 | 29.1321 | yes |
| 3 | `pivot(jump01)` | 34.3036 | — | 34.3036 | yes |
| 4 | `service_scan(dmz)` | 6.1491 | 0.77 | 5.3791 | yes |
| 5 | `service_scan(internal)` | 9.6734 | 4.16 | 5.5134 | — |
| 6 | `stop` | 0.0102 | — | 0.0102 | — |

First suboptimal action vs oracle at step 2.
