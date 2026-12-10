# Q-learning postmortem: ep_20261209T150231_q_learning_s82

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `host_discovery(corp)` | 40.9179 | 9.2259 | 31.692 | yes |
| 3 | `subnet_discovery(dmz)` | 3.0599 | — | 3.0599 | yes |
| 4 | `host_discovery(corp)` | 2.5237 | 0.8 | 1.7237 | yes |
| 5 | `host_discovery(corp)` | 1.7082 | 0.004 | 1.7042 | yes |
| 6 | `service_scan(corp)` | 16.0889 | — | 16.0889 | yes |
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

First suboptimal action vs oracle at step 2.
