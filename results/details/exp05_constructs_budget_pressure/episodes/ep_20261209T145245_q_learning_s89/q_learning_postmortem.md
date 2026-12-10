# Q-learning postmortem: ep_20261209T145245_q_learning_s89

| Step | Action | Q chosen | Runner-up | Margin | Suboptimal vs oracle |
| ---- | ------ | -------: | --------- | -----: | -------------------- |
| 1 | `service_scan(dmz)` | 74.4929 | 36.6706 | 37.8223 | — |
| 2 | `service_scan(dmz)` | 37.8316 | — | 37.8316 | yes |
| 3 | `service_scan(dmz)` | 1.7169 | — | 1.7169 | yes |
| 4 | `stop` | 2.8725 | — | 2.8725 | — |

First suboptimal action vs oracle at step 2.
