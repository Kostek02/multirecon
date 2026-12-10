# Q-learning postmortem: ep_20261209T151120_q_learning_s50

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `pivot(jump01)` | 91.5066 | 6.665 | 84.8416 | — |
| 3 | `service_scan(user_lan)` | 63.3859 | 14.9175 | 48.4684 | — |
| 4 | `pivot(files01)` | 41.1754 | 2.5074 | 38.668 | — |
| 5 | `host_discovery(server_lan)` | 9.3646 | 2.168 | 7.1966 | yes |
| 6 | `host_discovery(server_lan)` | 5.2515 | — | 5.2515 | yes |
| 7 | `service_scan(server_lan)` | 2.28 | — | 2.28 | — |
| 8 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 5.
