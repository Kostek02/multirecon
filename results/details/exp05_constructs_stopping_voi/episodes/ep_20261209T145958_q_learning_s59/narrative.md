# Episode narrative: ep_20261209T145958_q_learning_s59

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Seed:** 59
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=40.8647 | — |
| 2 | host_discovery(dmz) | 2 | 0.00 | Q margin=5.9312 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=9.2888 | — |
| 4 | subnet_discovery(internal) | 2 | 0.00 | Q margin=3.523 | — |
| 5 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145958_q_learning_s59  strategy=q_learning  seed=59  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.20   0.20   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=76.7428 margin=40.8647
      scan_duration_ms=0
   2  host_discovery(dmz)          +2h   0.60   0.20   0.00     19.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=7.1312 margin=5.9312
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.60   0.20   0.00     33.0      10
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=9.2888 margin=9.2888
   4  subnet_discovery(internal)  +1h,+1s   0.80   0.40   0.00     13.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=3.523 margin=3.523
      scan_duration_ms=0
   5  host_discovery(dmz)            —   0.80   0.40   0.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.80   0.40   0.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.80   0.40   0.00     14.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.80   0.40   0.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.80   0.40   0.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.80   0.40   0.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.80   0.40   0.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.80   0.40   0.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 12 steps, critical=0.00, service=0.40, reason=budget_exhausted
```
