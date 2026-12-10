# Q-learning postmortem: ep_20261209T145733_q_learning_s78

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `service_scan(dmz)` | 23.3681 | 3.8256 | 19.5426 | yes |
| 3 | `pivot(jump01)` | 19.0801 | 1.0235 | 18.0566 | yes |
| 4 | `host_discovery(dmz)` | 5.9063 | 0.8 | 5.1063 | yes |
| 5 | `host_discovery(internal)` | 5.7044 | — | 5.7044 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
