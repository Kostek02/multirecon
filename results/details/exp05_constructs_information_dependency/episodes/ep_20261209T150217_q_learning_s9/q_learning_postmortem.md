# Q-learning postmortem: ep_20261209T150217_q_learning_s9

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `host_discovery(corp)` | 40.9179 | 9.2259 | 31.692 | yes |
| 3 | `host_discovery(corp)` | 12.9768 | 0.8 | 12.1768 | yes |
| 4 | `service_scan(corp)` | 21.4238 | 4.5088 | 16.9149 | yes |
| 5 | `host_discovery(dmz)` | 3.2566 | — | 3.2566 | yes |
| 6 | `service_scan(corp)` | 3.2529 | — | 3.2529 | yes |
| 7 | `host_discovery(corp)` | 0.8037 | — | 0.8037 | — |
| 8 | `service_scan(ops)` | 7.897 | — | 7.897 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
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

First suboptimal action vs oracle at step 2.
