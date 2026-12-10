# Episode narrative: ep_20261209T151125_q_learning_s83

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 83
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.2725 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=43.0333 | — |
| 3 | service_scan(user_lan) | 6 | 0.00 | Q margin=36.079 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=12.5901 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=19.7734 | — |
| 6 | host_discovery(server_lan) | 1 | 1.00 | Q margin=4.2702 | — |
| 7 | service_scan(dmz) | 0 | 1.00 | Q margin=0.542 | redundant |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 12 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 14 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 15 | service_scan(dmz) | 1 | 1.00 | Q margin=0.0 | — |
| 16 | host_discovery(user_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 17 | service_scan(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 18 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 19 | service_scan(server_lan) | 0 | 1.00 | Q margin=0.38 | redundant |
| 20 | host_discovery(user_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 21 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 22 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 23 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 24 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 25 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 26 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T151125_q_learning_s83  strategy=q_learning  seed=83  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.38   0.38   0.00     33.0      35
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=49.5049 margin=43.0333
   3  service_scan(user_lan)    +3h,+3s   0.75   0.75   0.00     42.0      32
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=36.879 margin=36.079
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.88   0.75   0.00      9.0      31
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=12.5901 margin=12.5901
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.88   0.75   0.00     33.0      29
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=19.7734 margin=19.7734
   6  host_discovery(server_lan)     +1h   1.00   0.75   1.00      9.0      28 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=4.2702 margin=4.2702
      scan_duration_ms=0
   7  service_scan(dmz)              —   1.00   0.75   1.00     -5.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.542 margin=0.542
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(server_lan)       —   1.00   0.75   1.00     -3.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(server_lan)       —   1.00   0.75   1.00     -3.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(server_lan)       —   1.00   0.75   1.00     -3.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(server_lan)       —   1.00   0.75   1.00     -3.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  service_scan(dmz)            +1s   1.00   0.88   1.00      2.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(user_lan)       —   1.00   0.88   1.00     -3.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  service_scan(dmz)              —   1.00   0.88   1.00     -5.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  service_scan(server_lan)       —   1.00   0.88   1.00     -5.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.38 margin=0.38
      scan_duration_ms=0
  20  host_discovery(user_lan)       —   1.00   0.88   1.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  24  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  25  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  26  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 26 steps, critical=1.00, service=0.88, reason=budget_exhausted
Critical discovered at step 6
```
