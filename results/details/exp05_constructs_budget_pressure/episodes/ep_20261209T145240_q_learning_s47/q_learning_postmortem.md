# Q-learning postmortem: ep_20261209T145240_q_learning_s47

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `pivot(jump01)` | 42.5038 | 9.7086 | 32.7952 | — |
| 3 | `service_scan(internal)` | 10.5187 | 0.9 | 9.6187 | — |
| 4 | `stop` | None | -0.4 | 0.4 | — |

All logged steps match oracle action sequence (or oracle unavailable).
