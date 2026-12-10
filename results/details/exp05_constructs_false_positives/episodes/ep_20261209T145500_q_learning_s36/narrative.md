# Episode narrative: ep_20261209T145500_q_learning_s36

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Seed:** 36
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=69.9508 | redundant |
| 2 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 3 | host_discovery(dmz) | 3 | 0.00 | Q margin=0.0 | unseen_state |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=3.3 | — |
| 5 | host_discovery(internal) | 1 | 1.00 | Q margin=0.9 | — |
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
Episode: ep_20261209T145500_q_learning_s36  strategy=q_learning  seed=36  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=107.8812 margin=69.9508
      scan_duration_ms=0
   2  host_discovery(dmz)            —   0.00   0.00   0.00     -3.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   3  host_discovery(dmz)          +3h   0.60   0.00   0.00     29.0      11
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.60   0.00   0.00     33.0       9
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=3.3
   5  host_discovery(internal)     +1h   0.80   0.00   1.00      9.0       8 *crit*
      valid_actions=8
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       5
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       4
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       3
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       2
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       1
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.80   0.00   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 13 steps, critical=1.00, service=0.00, reason=budget_exhausted
Critical discovered at step 5
```
