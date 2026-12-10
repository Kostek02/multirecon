# Q-learning postmortem: ep_20261209T144412_q_learning_s32

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 85.9847 | 75.8791 | 10.1056 | — |
| 2 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 3 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 4 | `host_discovery(dmz)` | None | — | 0.0 | yes |
| 5 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 6 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 7 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 8 | `host_discovery(dmz)` | None | — | 0.0 | — |
| 9 | `pivot(jump01)` | 46.3 | 37.415 | 8.8849 | — |
| 10 | `host_discovery(internal)` | 14.0 | 12.0 | 2.0 | — |
| 11 | `stop` | None | -2.9507 | 2.9507 | — |

First suboptimal action vs oracle at step 2.
