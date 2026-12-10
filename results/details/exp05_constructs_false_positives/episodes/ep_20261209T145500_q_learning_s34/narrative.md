# Episode narrative: ep_20261209T145500_q_learning_s34

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Seed:** 34
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=69.9508 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=6.3555 | — |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=1.71 | — |
| 4 | host_discovery(internal) | 1 | 1.00 | Q margin=0.9 | — |
| 5 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 6 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145500_q_learning_s34  strategy=q_learning  seed=34  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=107.8812 margin=69.9508
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.3555 margin=6.3555
   3  host_discovery(dmz)          +1h   0.60   0.40   0.00      9.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=1.71 margin=1.71
      scan_duration_ms=0
   4  host_discovery(internal)     +1h   0.80   0.40   1.00      9.0       9 *crit*
      valid_actions=8
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   5  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       5
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       4
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       3
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       2
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.80   0.40   1.00     -3.0       1
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.80   0.40   1.00     14.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 13 steps, critical=1.00, service=0.40, reason=budget_exhausted
Critical discovered at step 4
```
