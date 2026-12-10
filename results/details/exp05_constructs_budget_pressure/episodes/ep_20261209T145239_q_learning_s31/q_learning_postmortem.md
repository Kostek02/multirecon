# Q-learning postmortem: ep_20261209T145239_q_learning_s31

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `subnet_discovery(dmz)` | 3.7356 | — | 3.7356 | yes |
| 3 | `host_discovery(dmz)` | 2.9498 | — | 2.9498 | yes |
| 4 | `service_scan(dmz)` | 11.7933 | — | 11.7933 | yes |
| 5 | `pivot(jump01)` | 16.5164 | — | 16.5164 | — |
| 6 | `host_discovery(internal)` | 3.9522 | 0.8 | 3.1522 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
