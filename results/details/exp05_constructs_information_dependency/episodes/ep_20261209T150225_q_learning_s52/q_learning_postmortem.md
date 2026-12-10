# Q-learning postmortem: ep_20261209T150225_q_learning_s52

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(corp)` | 77.7166 | 5.0714 | 72.6453 | — |
| 3 | `host_discovery(dmz)` | 3.9611 | — | 3.9611 | yes |
| 4 | `host_discovery(ops)` | 4.51 | — | 4.51 | yes |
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

First suboptimal action vs oracle at step 3.
