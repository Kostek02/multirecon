# Q-learning postmortem: ep_20261209T145245_q_learning_s95

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `service_scan(dmz)` | 37.8316 | — | 37.8316 | yes |
| 3 | `pivot(jump01)` | 40.9812 | 3.1427 | 37.8386 | yes |
| 4 | `host_discovery(internal)` | 9.5426 | 3.252 | 6.2906 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
