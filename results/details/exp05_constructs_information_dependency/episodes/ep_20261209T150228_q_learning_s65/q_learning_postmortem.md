# Q-learning postmortem: ep_20261209T150228_q_learning_s65

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(corp)` | 88.0904 | 26.9974 | 61.0929 | — |
| 3 | `service_scan(ops)` | 42.2782 | 1.3549 | 40.9233 | — |
| 4 | `pivot(bastion01)` | 18.081 | — | 18.081 | — |
| 5 | `host_discovery(corp)` | 3.8661 | — | 3.8661 | yes |
| 6 | `host_discovery(secure)` | 5.61 | — | 5.61 | yes |
| 7 | `host_discovery(corp)` | None | — | 0.0 | — |
| 8 | `host_discovery(corp)` | None | — | 0.0 | — |
| 9 | `host_discovery(corp)` | None | — | 0.0 | — |
| 10 | `host_discovery(corp)` | None | — | 0.0 | — |
| 11 | `host_discovery(corp)` | None | — | 0.0 | — |
| 12 | `host_discovery(corp)` | None | — | 0.0 | — |
| 13 | `host_discovery(corp)` | None | — | 0.0 | — |
| 14 | `host_discovery(corp)` | None | — | 0.0 | — |
| 15 | `host_discovery(corp)` | None | — | 0.0 | — |
| 16 | `host_discovery(corp)` | None | — | 0.0 | — |
| 17 | `host_discovery(corp)` | None | — | 0.0 | — |
| 18 | `host_discovery(corp)` | None | — | 0.0 | — |
| 19 | `host_discovery(corp)` | None | — | 0.0 | — |
| 20 | `host_discovery(corp)` | None | — | 0.0 | — |
| 21 | `host_discovery(corp)` | None | — | 0.0 | — |
| 22 | `host_discovery(corp)` | None | — | 0.0 | — |
| 23 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 5.
