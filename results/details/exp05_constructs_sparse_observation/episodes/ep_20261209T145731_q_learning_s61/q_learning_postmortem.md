# Q-learning postmortem: ep_20261209T145731_q_learning_s61

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `subnet_discovery(dmz)` | 13.4063 | 8.2119 | 5.1944 | yes |
| 3 | `pivot(jump01)` | 13.6737 | 1.9838 | 11.6899 | yes |
| 4 | `subnet_discovery(internal)` | 0.8777 | — | 0.8777 | yes |
| 5 | `host_discovery(internal)` | 1.2775 | — | 1.2775 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
