# Q-learning postmortem: ep_20261209T145239_q_learning_s34

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `pivot(jump01)` | 40.3276 | 3.4481 | 36.8795 | — |
| 3 | `service_scan(dmz)` | 14.0892 | 1.2 | 12.8892 | yes |
| 4 | `host_discovery(internal)` | 9.5426 | 3.252 | 6.2906 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
