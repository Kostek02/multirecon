# Q-learning postmortem: ep_20261209T150217_q_learning_s8

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `service_scan(dmz)` | 74.7199 | 5.2002 | 69.5198 | yes |
| 3 | `service_scan(corp)` | 54.9052 | 14.6183 | 40.2869 | yes |
| 4 | `subnet_discovery(corp)` | 22.9483 | 2.5948 | 20.3534 | yes |
| 5 | `subnet_discovery(ops)` | 38.2134 | 3.9 | 34.3134 | yes |
| 6 | `service_scan(ops)` | 16.3835 | — | 16.3835 | yes |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 11 | `host_discovery(ops)` | None | — | 0.0 | — |
| 12 | `host_discovery(ops)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 14 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 15 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 16 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 17 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 18 | `host_discovery(ops)` | None | — | 0.0 | — |
| 19 | `host_discovery(ops)` | None | — | 0.0 | — |
| 20 | `host_discovery(ops)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
