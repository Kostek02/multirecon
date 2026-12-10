# Q-learning postmortem: ep_20261209T145727_q_learning_s14

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 23.6525 | 4.3165 | 19.336 | yes |
| 3 | `service_scan(dmz)` | 4.6719 | — | 4.6719 | yes |
| 4 | `host_discovery(dmz)` | 0.9 | — | 0.9 | yes |
| 5 | `pivot(jump01)` | None | — | 0.0 | — |
| 6 | `service_scan(dmz)` | 2.1092 | — | 2.1092 | — |
| 7 | `host_discovery(internal)` | 1.71 | — | 1.71 | — |

First suboptimal action vs oracle at step 2.
