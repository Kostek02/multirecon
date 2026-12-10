# Q-learning postmortem: ep_20261209T150926_q_learning_s60

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `pivot(jump01)` | 44.201 | 7.9431 | 36.258 | — |
| 3 | `subnet_discovery(internal)` | 12.1408 | 4.8146 | 7.3262 | yes |
| 4 | `host_discovery(internal)` | 12.4936 | 4.5264 | 7.9672 | yes |
| 5 | `stop` | None | -0.1275 | 0.1275 | — |

First suboptimal action vs oracle at step 3.
