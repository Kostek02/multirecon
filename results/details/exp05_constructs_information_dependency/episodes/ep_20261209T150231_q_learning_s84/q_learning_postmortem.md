# Q-learning postmortem: ep_20261209T150231_q_learning_s84

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `subnet_discovery(dmz)` | 20.4785 | 0.9 | 19.5785 | yes |
| 3 | `service_scan(dmz)` | 35.2497 | — | 35.2497 | yes |
| 4 | `service_scan(corp)` | 51.5538 | 13.752 | 37.8018 | yes |
| 5 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 6 | `host_discovery(corp)` | None | — | 0.0 | yes |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `service_scan(corp)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | 1.5926 | 0.099 | 1.4936 | — |
| 10 | `service_scan(ops)` | 18.0079 | — | 18.0079 | — |
| 11 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 12 | `host_discovery(corp)` | None | — | 0.0 | — |
| 13 | `host_discovery(corp)` | None | — | 0.0 | — |
| 14 | `host_discovery(corp)` | None | — | 0.0 | — |
| 15 | `host_discovery(corp)` | None | — | 0.0 | — |
| 16 | `host_discovery(corp)` | None | — | 0.0 | — |
| 17 | `host_discovery(corp)` | None | — | 0.0 | — |
| 18 | `host_discovery(corp)` | None | — | 0.0 | — |
| 19 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
