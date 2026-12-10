# Q-learning postmortem: ep_20261209T151125_q_learning_s81

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `pivot(jump01)` | 91.5066 | 6.665 | 84.8416 | — |
| 3 | `service_scan(user_lan)` | 63.3859 | 14.9175 | 48.4684 | — |
| 4 | `service_scan(user_lan)` | 16.3407 | — | 16.3407 | yes |
| 5 | `pivot(files01)` | 38.9186 | — | 38.9186 | yes |
| 6 | `service_scan(server_lan)` | 8.1934 | — | 8.1934 | yes |
| 7 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 4.
