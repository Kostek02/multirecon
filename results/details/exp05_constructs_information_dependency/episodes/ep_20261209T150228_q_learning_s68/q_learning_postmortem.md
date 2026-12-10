# Q-learning postmortem: ep_20261209T150228_q_learning_s68

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 110.6047 | 58.6604 | 51.9443 | — |
| 2 | `host_discovery(dmz)` | 10.2384 | 1.8 | 8.4384 | yes |
| 3 | `stop` | None | -0.3 | 0.3 | yes |

First suboptimal action vs oracle at step 2.
