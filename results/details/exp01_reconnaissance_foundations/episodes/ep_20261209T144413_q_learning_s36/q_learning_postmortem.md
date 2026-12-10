# Q-learning postmortem: ep_20261209T144413_q_learning_s36

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 85.9847 | 75.8791 | 10.1056 | — |
| 2 | `service_scan(dmz)` | 85.9847 | 75.8791 | 10.1056 | yes |
| 3 | `pivot(jump01)` | 46.3 | 37.415 | 8.8849 | yes |
| 4 | `host_discovery(internal)` | 14.0 | 12.0 | 2.0 | yes |
| 5 | `stop` | None | -2.9507 | 2.9507 | — |

First suboptimal action vs oracle at step 2.
