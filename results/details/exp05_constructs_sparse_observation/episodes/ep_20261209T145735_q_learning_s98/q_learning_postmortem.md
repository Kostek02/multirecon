# Q-learning postmortem: ep_20261209T145735_q_learning_s98

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `pivot(jump01)` | 36.3972 | 2.3735 | 34.0237 | — |
| 3 | `service_scan(internal)` | 7.359 | 0.649 | 6.71 | — |
| 4 | `service_scan(dmz)` | 4.2265 | — | 4.2265 | yes |
| 5 | `host_discovery(internal)` | 4.1733 | — | 4.1733 | — |
| 6 | `service_scan(internal)` | None | — | 0.0 | — |
| 7 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 4.
