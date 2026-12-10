# Q-learning postmortem: ep_20261209T150220_q_learning_s23

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `host_discovery(dmz)` | 3.9771 | — | 3.9771 | yes |
| 3 | `service_scan(dmz)` | 3.8643 | — | 3.8643 | yes |
| 4 | `host_discovery(corp)` | 27.6145 | — | 27.6145 | yes |
| 5 | `service_scan(corp)` | 23.9713 | 0.0437 | 23.9276 | yes |
| 6 | `host_discovery(ops)` | 22.1219 | — | 22.1219 | yes |
| 7 | `service_scan(ops)` | 2.28 | — | 2.28 | — |
| 8 | `host_discovery(ops)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | 0.2957 | — | 0.2957 | — |
| 11 | `pivot(bastion01)` | 6.27 | — | 6.27 | — |
| 12 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 14 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 15 | `host_discovery(corp)` | None | — | 0.0 | — |
| 16 | `host_discovery(corp)` | None | — | 0.0 | — |
| 17 | `host_discovery(corp)` | None | — | 0.0 | — |
| 18 | `host_discovery(corp)` | None | — | 0.0 | — |
| 19 | `host_discovery(corp)` | None | — | 0.0 | — |
| 20 | `host_discovery(corp)` | None | — | 0.0 | — |
| 21 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
