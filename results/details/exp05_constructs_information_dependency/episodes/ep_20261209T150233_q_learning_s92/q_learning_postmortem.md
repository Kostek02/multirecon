# Q-learning postmortem: ep_20261209T150233_q_learning_s92

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(corp)` | 88.0904 | 26.9974 | 61.0929 | — |
| 3 | `subnet_discovery(ops)` | 37.787 | 12.447 | 25.34 | yes |
| 4 | `host_discovery(ops)` | 4.3426 | — | 4.3426 | yes |
| 5 | `service_scan(ops)` | 20.4824 | — | 20.4824 | yes |
| 6 | `host_discovery(ops)` | None | — | 0.0 | yes |
| 7 | `host_discovery(ops)` | None | — | 0.0 | — |
| 8 | `host_discovery(ops)` | None | — | 0.0 | — |
| 9 | `host_discovery(ops)` | None | — | 0.0 | — |
| 10 | `host_discovery(ops)` | None | — | 0.0 | — |
| 11 | `host_discovery(dmz)` | 0.0135 | — | 0.0135 | — |
| 12 | `pivot(bastion01)` | 6.27 | — | 6.27 | — |
| 13 | `host_discovery(ops)` | None | — | 0.0 | — |
| 14 | `host_discovery(ops)` | None | — | 0.0 | — |
| 15 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 16 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 17 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 18 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 19 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 20 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 21 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 22 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
