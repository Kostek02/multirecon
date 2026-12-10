# Episode narrative: ep_20261209T151126_q_learning_s88

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 88
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.2725 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=65.0598 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=80.7637 | — |
| 4 | service_scan(user_lan) | 6 | 0.00 | Q margin=54.4802 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=38.9186 | — |
| 6 | service_scan(server_lan) | 0 | 0.00 | Q margin=8.1934 | redundant |
| 7 | subnet_discovery(server_lan) | 1 | 1.00 | Q margin=2.9269 | — |
| 8 | service_scan(server_lan) | 0 | 1.00 | Q margin=0.819 | redundant |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(user_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 11 | host_discovery(user_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 12 | service_scan(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 14 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 15 | host_discovery(user_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 16 | service_scan(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 17 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 18 | host_discovery(user_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 19 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 20 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 21 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 22 | host_discovery(server_lan) | 0 | 1.00 | Q margin=0.0 | redundant |
| 23 | stop | 0 | 1.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T151126_q_learning_s88  strategy=q_learning  seed=88  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0      34
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=66.581 margin=65.0598
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      32
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=82.6545 margin=80.7637
   4  service_scan(user_lan)    +3h,+3s   0.88   0.88   0.00     42.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=57.8002 margin=54.4802
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.88   0.88   0.00     33.0      27
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=38.9186 margin=38.9186
   6  service_scan(server_lan)       —   0.88   0.88   0.00     -5.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=8.1934 margin=8.1934
      scan_duration_ms=0
   7  subnet_discovery(server_lan)     +1h   1.00   0.88   1.00      8.0      22 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=2.9269 margin=2.9269
      scan_duration_ms=0
   8  service_scan(server_lan)       —   1.00   0.88   1.00     -5.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.819 margin=0.819
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(user_lan)       —   1.00   0.88   1.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(user_lan)       —   1.00   0.88   1.00     -3.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  service_scan(dmz)              —   1.00   0.88   1.00     -5.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   1.00   0.88   1.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(user_lan)       —   1.00   0.88   1.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  service_scan(dmz)              —   1.00   0.88   1.00     -5.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(user_lan)       —   1.00   0.88   1.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  22  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  23  stop                           —   1.00   0.88   1.00      0.0       1
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=16
      q_learning: Q=0.0 margin=0.3

Finished: 23 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 7
```
