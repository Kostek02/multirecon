# Q-learning postmortem: ep_20261209T145244_q_learning_s83

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `pivot(jump01)` | 3.3 | — | 3.3 | — |
| 3 | `host_discovery(dmz)` | 0.9 | — | 0.9 | yes |
| 4 | `service_scan(dmz)` | 0.2 | — | 0.2 | yes |
| 5 | `host_discovery(internal)` | 0.919 | — | 0.919 | — |
| 6 | `subnet_discovery(internal)` | 0.32 | — | 0.32 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
