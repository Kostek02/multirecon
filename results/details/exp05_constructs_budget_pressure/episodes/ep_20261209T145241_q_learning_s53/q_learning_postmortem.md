# Q-learning postmortem: ep_20261209T145241_q_learning_s53

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `service_scan(dmz)` | 41.103 | 3.3 | 37.803 | yes |
| 3 | `pivot(jump01)` | 9.2535 | — | 9.2535 | yes |
| 4 | `host_discovery(internal)` | 3.1483 | — | 3.1483 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
