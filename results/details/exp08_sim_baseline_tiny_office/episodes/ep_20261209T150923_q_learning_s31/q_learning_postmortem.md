# Q-learning postmortem: ep_20261209T150923_q_learning_s31

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 7.5292 | 1.8 | 5.7292 | yes |
| 3 | `service_scan(dmz)` | 9.5405 | 3.3 | 6.2405 | yes |
| 4 | `pivot(jump01)` | 24.8816 | 1.5094 | 23.3722 | yes |
| 5 | `service_scan(internal)` | 9.6734 | 4.16 | 5.5134 | — |
| 6 | `stop` | 0.0102 | — | 0.0102 | — |

First suboptimal action vs oracle at step 2.
