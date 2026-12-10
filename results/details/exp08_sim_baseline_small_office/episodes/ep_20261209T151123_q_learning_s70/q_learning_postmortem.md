# Q-learning postmortem: ep_20261209T151123_q_learning_s70

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 123.5116 | 54.239 | 69.2725 | — |
| 2 | `service_scan(dmz)` | 36.5411 | 6.5179 | 30.0232 | yes |
| 3 | `pivot(jump01)` | 82.6545 | 1.8908 | 80.7637 | yes |
| 4 | `service_scan(user_lan)` | 57.8002 | 3.32 | 54.4802 | yes |
| 5 | `pivot(files01)` | 38.9186 | — | 38.9186 | yes |
| 6 | `service_scan(server_lan)` | 8.1934 | — | 8.1934 | yes |
| 7 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
