# Q-learning postmortem: ep_20261209T145733_q_learning_s80

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 23.3681 | 3.8256 | 19.5426 | yes |
| 3 | `host_discovery(dmz)` | 1.5211 | — | 1.5211 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `pivot(jump01)` | None | — | 0.0 | — |
| 6 | `stop` | 0.076 | — | 0.076 | — |

First suboptimal action vs oracle at step 2.
