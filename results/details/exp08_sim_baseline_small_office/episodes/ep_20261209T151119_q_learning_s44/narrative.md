# Episode narrative: ep_20261209T151119_q_learning_s44

- **Strategy:** q_learning
- **Scenario:** small_office
- **Seed:** 44
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.2725 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=65.0598 | redundant |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=1.1911 | redundant |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=2.28 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=0.0 | — |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(user_lan) | 3 | 0.00 | Q margin=0.0 | — |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | service_scan(user_lan) | 3 | 0.00 | Q margin=1.5135 | — |
| 11 | pivot(files01) | 1 | 0.00 | Q margin=6.27 | — |
| 12 | host_discovery(server_lan) | 0 | 0.00 | Q margin=2.458 | redundant |
| 13 | service_scan(server_lan) | 2 | 1.00 | Q margin=2.28 | — |
| 14 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T151119_q_learning_s44  strategy=q_learning  seed=44  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.38   0.38   0.00     42.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=123.5116 margin=69.2725
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.38   0.38   0.00     -5.0      34
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=66.581 margin=65.0598
      scan_duration_ms=0
   3  service_scan(dmz)              —   0.38   0.38   0.00     -5.0      31
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.1911 margin=1.1911
      scan_duration_ms=0
   4  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0      28
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=2.28 margin=2.28
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      26
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
   6  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0      25
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(user_lan)     +3h   0.88   0.50   0.00     29.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.88   0.50   0.00     -3.0      23
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.88   0.50   0.00     -3.0      22
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  service_scan(user_lan)       +3s   0.88   0.88   0.00     12.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=1.5135 margin=1.5135
      scan_duration_ms=0
  11  pivot(files01)             +1net   0.88   0.88   0.00     33.0      17
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.27 margin=6.27
  12  host_discovery(server_lan)       —   0.88   0.88   0.00     -3.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=2.458 margin=2.458
      scan_duration_ms=0
  13  service_scan(server_lan)  +1h,+1s   1.00   1.00   1.00     12.0      13 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=2.28 margin=2.28
      scan_duration_ms=0
  14  stop                           —   1.00   1.00   1.00      0.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 14 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 13
```
