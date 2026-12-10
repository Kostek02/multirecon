# Q-learning postmortem: ep_20261209T145457_q_learning_s2

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 107.8812 | 37.9305 | 69.9508 | — |
| 2 | `service_scan(dmz)` | 30.9616 | 0.9 | 30.0616 | yes |
| 3 | `pivot(decoy01)` | 47.2046 | 2.9304 | 44.2742 | yes |
| 4 | `pivot(jump01)` | 37.1585 | 1.4855 | 35.673 | yes |
| 5 | `host_discovery(honeypot)` | 11.418 | 1.2 | 10.218 | — |
| 6 | `host_discovery(internal)` | 7.4603 | — | 7.4603 | — |
| 7 | `host_discovery(dmz)` | 2.0555 | — | 2.0555 | — |
| 8 | `service_scan(internal)` | 1.6841 | — | 1.6841 | — |

First suboptimal action vs oracle at step 2.
