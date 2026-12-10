# Q-learning postmortem: ep_20261209T150230_q_learning_s78

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(corp)` | 76.4992 | 14.3439 | 62.1553 | — |
| 3 | `subnet_discovery(ops)` | 29.3616 | 7.41 | 21.9516 | yes |
| 4 | `host_discovery(dmz)` | 4.6573 | — | 4.6573 | yes |
| 5 | `service_scan(ops)` | 2.0135 | — | 2.0135 | yes |
| 6 | `pivot(bastion01)` | 6.27 | — | 6.27 | yes |
| 7 | `host_discovery(ops)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | 0.0705 | — | 0.0705 | — |
| 9 | `host_discovery(secure)` | 7.41 | — | 7.41 | — |
| 10 | `host_discovery(ops)` | None | — | 0.0 | — |
| 11 | `service_scan(dmz)` | 0.38 | — | 0.38 | — |
| 12 | `service_scan(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(ops)` | None | — | 0.0 | — |
| 14 | `host_discovery(secure)` | None | — | 0.0 | — |
| 15 | `service_scan(corp)` | None | — | 0.0 | — |
| 16 | `host_discovery(secure)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 3.
