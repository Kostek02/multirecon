# Q-learning postmortem: ep_20261209T150231_q_learning_s81

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(corp)` | 88.0904 | 26.9974 | 61.0929 | — |
| 3 | `service_scan(ops)` | 35.0641 | 6.41 | 28.6541 | — |
| 4 | `host_discovery(corp)` | 2.092 | — | 2.092 | yes |
| 5 | `host_discovery(ops)` | None | — | 0.0 | yes |
| 6 | `host_discovery(dmz)` | 0.5617 | — | 0.5617 | yes |
| 7 | `pivot(bastion01)` | 11.3487 | — | 11.3487 | — |
| 8 | `host_discovery(secure)` | 2.9 | — | 2.9 | — |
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

First suboptimal action vs oracle at step 4.
