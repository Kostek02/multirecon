# Q-learning postmortem: ep_20261209T145729_q_learning_s33

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `subnet_discovery(dmz)` | 13.4063 | 8.2119 | 5.1944 | yes |
| 3 | `pivot(jump01)` | 16.8155 | 1.3957 | 15.4198 | yes |
| 4 | `host_discovery(dmz)` | 3.4697 | — | 3.4697 | yes |
| 5 | `host_discovery(dmz)` | 0.9746 | — | 0.9746 | — |
| 6 | `service_scan(dmz)` | 1.5113 | — | 1.5113 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(internal)` | 0.9 | — | 0.9 | — |
| 9 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 10 | `host_discovery(dmz)` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
