# Q-learning postmortem: ep_20261209T145244_q_learning_s82

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `pivot(jump01)` | 40.3276 | 3.4481 | 36.8795 | — |
| 3 | `service_scan(dmz)` | 14.0892 | 1.2 | 12.8892 | yes |
| 4 | `service_scan(internal)` | 1.2 | — | 1.2 | yes |
| 5 | `host_discovery(internal)` | None | — | 0.0 | — |
| 6 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 3.
