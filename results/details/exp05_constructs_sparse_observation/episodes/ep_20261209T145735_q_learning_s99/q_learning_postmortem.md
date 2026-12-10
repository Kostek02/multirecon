# Q-learning postmortem: ep_20261209T145735_q_learning_s99

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 48.5281 | 22.7035 | 25.8246 | — |
| 2 | `pivot(jump01)` | 35.6311 | — | 35.6311 | — |
| 3 | `service_scan(internal)` | 4.7075 | 1.52 | 3.1875 | — |
| 4 | `stop` | None | — | 0.0 | — |

All logged steps match oracle action sequence (or oracle unavailable).
