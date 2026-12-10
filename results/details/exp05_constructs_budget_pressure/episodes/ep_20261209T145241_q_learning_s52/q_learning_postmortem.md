# Q-learning postmortem: ep_20261209T145241_q_learning_s52

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `pivot(jump01)` | 42.5038 | 9.7086 | 32.7952 | — |
| 3 | `service_scan(internal)` | 10.5187 | 0.9 | 9.6187 | — |
| 4 | `host_discovery(internal)` | 9.5426 | 3.252 | 6.2906 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 4.
