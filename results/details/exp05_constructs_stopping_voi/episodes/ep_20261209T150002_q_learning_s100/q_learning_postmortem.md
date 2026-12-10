# Q-learning postmortem: ep_20261209T150002_q_learning_s100

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 76.7428 | 35.8781 | 40.8647 | — |
| 2 | `pivot(jump01)` | 50.0405 | 13.4814 | 36.5591 | — |
| 3 | `service_scan(internal)` | 19.6461 | 5.5101 | 14.136 | — |
| 4 | `subnet_discovery(internal)` | 14.1947 | — | 14.1947 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 4.
