# Q-learning postmortem: ep_20261209T150000_q_learning_s83

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 76.7428 | 35.8781 | 40.8647 | — |
| 2 | `service_scan(dmz)` | 1.5135 | — | 1.5135 | yes |
| 3 | `pivot(jump01)` | 9.2622 | — | 9.2622 | yes |
| 4 | `service_scan(internal)` | 3.252 | — | 3.252 | yes |
| 5 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
