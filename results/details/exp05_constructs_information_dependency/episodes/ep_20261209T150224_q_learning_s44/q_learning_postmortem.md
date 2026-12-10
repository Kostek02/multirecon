# Q-learning postmortem: ep_20261209T150224_q_learning_s44

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(corp)` | 76.4992 | 14.3439 | 62.1553 | — |
| 3 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 4 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 6 | `host_discovery(dmz)` | 0.9 | — | 0.9 | yes |
| 7 | `service_scan(corp)` | None | — | 0.0 | — |
| 8 | `subnet_discovery(ops)` | 3.2955 | — | 3.2955 | — |
| 9 | `service_scan(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(corp)` | 0.1019 | — | 0.1019 | — |
| 11 | `service_scan(ops)` | 4.554 | — | 4.554 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 14 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 15 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 16 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 17 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 18 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 19 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
