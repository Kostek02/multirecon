# Q-learning postmortem: ep_20261209T150220_q_learning_s25

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `subnet_discovery(dmz)` | 20.4785 | 0.9 | 19.5785 | yes |
| 3 | `service_scan(dmz)` | 2.7 | — | 2.7 | yes |
| 4 | `service_scan(corp)` | 51.5538 | 13.752 | 37.8018 | yes |
| 5 | `subnet_discovery(ops)` | 38.2134 | 3.9 | 34.3134 | yes |
| 6 | `service_scan(ops)` | 16.3835 | — | 16.3835 | yes |
| 7 | `pivot(bastion01)` | 18.8879 | — | 18.8879 | — |
| 8 | `host_discovery(secure)` | 11.7021 | — | 11.7021 | — |
| 9 | `host_discovery(ops)` | None | — | 0.0 | — |
| 10 | `host_discovery(ops)` | None | — | 0.0 | — |
| 11 | `host_discovery(ops)` | None | — | 0.0 | — |
| 12 | `service_scan(dmz)` | None | — | 0.0 | — |
| 13 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 14 | `service_scan(corp)` | None | — | 0.0 | — |
| 15 | `host_discovery(corp)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
