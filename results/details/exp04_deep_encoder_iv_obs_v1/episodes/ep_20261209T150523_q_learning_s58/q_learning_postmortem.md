# Q-learning postmortem: ep_20261209T150523_q_learning_s58

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 230.9285 | 147.644 | 83.2845 | — |
| 2 | `service_scan(dmz)` | 182.4395 | 54.8966 | 127.5429 | yes |
| 3 | `pivot(apex01)` | 183.92 | 93.8751 | 90.0449 | yes |
| 4 | `service_scan(sink)` | 163.5557 | 51.6963 | 111.8594 | yes |
| 5 | `pivot(jump01)` | 117.4838 | 18.9613 | 98.5225 | yes |
| 6 | `subnet_discovery(corp)` | 91.8433 | 24.1013 | 67.742 | yes |
| 7 | `pivot(bridge01)` | 66.9914 | 34.5675 | 32.4239 | yes |
| 8 | `host_discovery(corp)` | 49.4973 | 7.6811 | 41.8162 | yes |
| 9 | `host_discovery(ops)` | 52.4551 | 8.569 | 43.8861 | — |
| 10 | `pivot(relay01)` | 37.5789 | 2.28 | 35.2989 | — |
| 11 | `service_scan(dc)` | 10.5183 | 1.7792 | 8.7391 | — |
| 12 | `stop` | None | — | 0.0 | — |

First suboptimal action vs oracle at step 2.
