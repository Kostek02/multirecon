# Episode narrative: ep_20261209T151118_q_learning_s35

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 35
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.2725 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=57.46 | redundant |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=3.3168 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=9.2185 | — |
| 5 | host_discovery(user_lan) | 3 | 0.00 | Q margin=5.51 | — |
| 6 | pivot(files01) | 1 | 0.00 | Q margin=0.0 | — |
| 7 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(server_lan) | 1 | 1.00 | Q margin=0.0 | — |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 22 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 23 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 24 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 25 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 26 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 27 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 28 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 29 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 30 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 31 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 32 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 33 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 34 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T151118_q_learning_s35  strategy=q_learning  seed=35  backend=stochastic_fixture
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
      q_learning: Q=60.76 margin=57.46
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.50   0.38   0.00      9.0      33
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3168 margin=3.3168
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.38   0.00     33.0      31
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=9.2185 margin=9.2185
   5  host_discovery(user_lan)     +3h   0.88   0.38   0.00     29.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=5.51 margin=5.51
      scan_duration_ms=0
   6  pivot(files01)             +1net   0.88   0.38   0.00     33.0      28
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
   7  host_discovery(dmz)            —   0.88   0.38   0.00     -3.0      27
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(server_lan)     +1h   1.00   0.38   1.00      9.0      26 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  24  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  25  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  26  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  27  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  28  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  29  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  30  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  31  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  32  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  33  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  34  host_discovery(dmz)            —   1.00   0.38   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 34 steps, critical=1.00, service=0.38, reason=budget_exhausted
Critical discovered at step 8
```
