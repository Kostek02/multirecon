# Episode narrative: ep_20261209T151121_q_learning_s54

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 54
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.2725 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=30.0232 | redundant |
| 3 | subnet_discovery(dmz) | 1 | 0.00 | Q margin=2.3582 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=6.2731 | — |
| 5 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.3872 | redundant |
| 6 | host_discovery(user_lan) | 2 | 0.00 | Q margin=8.1284 | — |
| 7 | host_discovery(user_lan) | 1 | 0.00 | Q margin=0.0 | — |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 22 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 23 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 24 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 25 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 26 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 27 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 28 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 29 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 30 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 31 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 32 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 33 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |
| 34 | host_discovery(user_lan) | 0 | 0.00 | Q margin=0.0 | redundant |

## ASCII summary

```
Episode: ep_20261209T151121_q_learning_s54  strategy=q_learning  seed=54  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.38   0.38   0.00     -5.0      34
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=36.5411 margin=30.0232
      scan_duration_ms=0
   3  subnet_discovery(dmz)        +1h   0.50   0.38   0.00      8.0      32
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=2.3582 margin=2.3582
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.38   0.00     33.0      30
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.2731 margin=6.2731
   5  host_discovery(dmz)            —   0.50   0.38   0.00     -3.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.3872 margin=0.3872
      scan_duration_ms=0
   6  host_discovery(user_lan)     +2h   0.75   0.38   0.00     19.0      28
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=8.1284 margin=8.1284
      scan_duration_ms=0
   7  host_discovery(user_lan)     +1h   0.88   0.38   0.00      9.0      27
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      26
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      25
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      24
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      23
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      22
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      21
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      20
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      17
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      14
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      12
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      11
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  24  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      10
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  25  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  26  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  27  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  28  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  29  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       5
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  30  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       4
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  31  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       3
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  32  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       2
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  33  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       1
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  34  host_discovery(user_lan)       —   0.88   0.38   0.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 34 steps, critical=0.00, service=0.38, reason=budget_exhausted
```
