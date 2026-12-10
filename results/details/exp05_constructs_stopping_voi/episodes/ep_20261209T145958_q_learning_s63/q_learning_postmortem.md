# Q-learning postmortem: ep_20261209T145958_q_learning_s63

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 76.7428 | 35.8781 | 40.8647 | — |
| 2 | `service_scan(dmz)` | 33.7007 | 4.971 | 28.7297 | yes |
| 3 | `pivot(jump01)` | 42.8062 | 0.3135 | 42.4927 | yes |
| 4 | `service_scan(internal)` | 19.2284 | 3.0951 | 16.1333 | yes |
| 5 | `subnet_discovery(internal)` | 12.4333 | 0.1235 | 12.3098 | — |
| 6 | `subnet_discovery(internal)` | 9.3663 | 0.2346 | 9.1317 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
