# Q-learning postmortem: ep_20261209T145728_q_learning_s18

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `pivot(jump01)` | 36.3972 | 2.3735 | 34.0237 | — |
| 3 | `service_scan(internal)` | 7.359 | 0.649 | 6.71 | — |
| 4 | `host_discovery(dmz)` | 5.1394 | — | 5.1394 | yes |
| 5 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 4.
