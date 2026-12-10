# Q-learning postmortem: ep_20261209T150927_q_learning_s67

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 32.2726 | 7.515 | 24.7577 | yes |
| 3 | `host_discovery(dmz)` | 0.6846 | — | 0.6846 | yes |
| 4 | `service_scan(dmz)` | 3.375 | — | 3.375 | yes |
| 5 | `pivot(jump01)` | 16.3312 | — | 16.3312 | — |
| 6 | `subnet_discovery(internal)` | 8.2589 | 0.5778 | 7.6811 | — |
| 7 | `subnet_discovery(internal)` | 2.9564 | 1.2 | 1.7564 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
