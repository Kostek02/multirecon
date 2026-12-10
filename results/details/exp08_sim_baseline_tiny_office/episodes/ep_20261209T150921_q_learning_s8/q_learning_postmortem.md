# Q-learning postmortem: ep_20261209T150921_q_learning_s8

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 33.0127 | 3.8805 | 29.1321 | yes |
| 3 | `pivot(jump01)` | None | — | 0.0 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `service_scan(dmz)` | None | — | 0.0 | — |
| 6 | `subnet_discovery(internal)` | 8.2589 | 0.5778 | 7.6811 | — |
| 7 | `subnet_discovery(internal)` | 2.9564 | 1.2 | 1.7564 | — |
| 8 | `stop` | 0.1983 | -0.3 | 0.4983 | — |

First suboptimal action vs oracle at step 2.
