# Q-learning postmortem: ep_20261209T145240_q_learning_s40

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `service_scan(dmz)` | 41.103 | 3.3 | 37.803 | yes |
| 3 | `pivot(jump01)` | 40.9812 | 3.1427 | 37.8386 | yes |
| 4 | `host_discovery(internal)` | 9.5426 | 3.252 | 6.2906 | yes |
| 5 | `service_scan(internal)` | 7.7768 | 0.8 | 6.9768 | — |
| 6 | `stop` | None | -0.3 | 0.3 | — |

First suboptimal action vs oracle at step 2.
