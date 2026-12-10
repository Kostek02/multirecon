# Q-learning postmortem: ep_20261209T150228_q_learning_s67

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `subnet_discovery(corp)` | 24.7585 | — | 24.7585 | yes |
| 3 | `subnet_discovery(dmz)` | 1.8 | — | 1.8 | yes |
| 4 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 5 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 6 | `host_discovery(corp)` | None | — | 0.0 | yes |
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
| 24 | `host_discovery(corp)` | None | — | 0.0 | — |
| 25 | `host_discovery(corp)` | None | — | 0.0 | — |
| 26 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
