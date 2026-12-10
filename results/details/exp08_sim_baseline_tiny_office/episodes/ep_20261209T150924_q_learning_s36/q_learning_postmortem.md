# Q-learning postmortem: ep_20261209T150924_q_learning_s36

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.5907 | 38.4113 | 36.1793 | — |
| 2 | `host_discovery(dmz)` | 7.5292 | 1.8 | 5.7292 | yes |
| 3 | `service_scan(dmz)` | 9.5405 | 3.3 | 6.2405 | yes |
| 4 | `pivot(jump01)` | 24.8816 | 1.5094 | 23.3722 | yes |
| 5 | `service_scan(internal)` | 9.6734 | 4.16 | 5.5134 | — |
| 6 | `host_discovery(internal)` | 6.9203 | 1.3 | 5.6203 | — |
| 7 | `host_discovery(internal)` | 2.6685 | — | 2.6685 | — |
| 8 | `stop` | 0.1983 | -0.3 | 0.4983 | — |

First suboptimal action vs oracle at step 2.
