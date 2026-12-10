# Q-learning postmortem: ep_20261209T150524_q_learning_s59

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 118.5358 | 1.8 | 116.7358 | yes |
| 3 | `service_scan(dmz)` | 118.5358 | 1.8 | 116.7358 | yes |
| 4 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 5 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 6 | `stop` | 0.0899 | — | 0.0899 | yes |

First suboptimal action vs oracle at step 2.
