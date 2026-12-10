# Episode narrative: ep_20261209T151127_q_learning_s97

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 97
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=69.2725 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=84.8416 | — |
| 3 | service_scan(user_lan) | 4 | 0.00 | Q margin=48.4684 | — |
| 4 | pivot(files01) | 1 | 0.00 | Q margin=23.9387 | — |
| 5 | host_discovery(server_lan) | 1 | 1.00 | Q margin=4.9917 | — |
| 6 | host_discovery(user_lan) | 1 | 1.00 | Q margin=2.242 | — |
| 7 | service_scan(server_lan) | 1 | 1.00 | Q margin=0.0 | — |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 10 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 11 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 12 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 14 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 15 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 16 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 17 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 18 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 19 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 20 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 21 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 22 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 23 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 24 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 25 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 26 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 27 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 28 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 29 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 30 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 31 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 32 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |

## ASCII summary

```
Episode: ep_20261209T151127_q_learning_s97  strategy=q_learning  seed=97  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.50   0.50   0.00     57.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      35
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=91.5066 margin=84.8416
   3  service_scan(user_lan)    +2h,+2s   0.75   0.75   0.00     27.0      32
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=63.3859 margin=48.4684
      scan_duration_ms=0
   4  pivot(files01)             +1net   0.75   0.75   0.00     33.0      30
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=24.7387 margin=23.9387
   5  host_discovery(server_lan)     +1h   0.88   0.75   1.00      9.0      29 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=5.7917 margin=4.9917
      scan_duration_ms=0
   6  host_discovery(user_lan)     +1h   1.00   0.75   1.00      9.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=2.242 margin=2.242
      scan_duration_ms=0
   7  service_scan(server_lan)     +1s   1.00   0.88   1.00      2.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  24  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  25  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  26  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  27  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  28  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  29  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  30  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  31  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  32  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 32 steps, critical=1.00, service=0.88, reason=budget_exhausted
Critical discovered at step 5
```
