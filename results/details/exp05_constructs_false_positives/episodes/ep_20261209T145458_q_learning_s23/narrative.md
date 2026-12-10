# Episode narrative: ep_20261209T145458_q_learning_s23

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=69.9508 | — |
| 2 | host_discovery(dmz) | 2 | 0.00 | Q margin=5.964 | — |
| 3 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 4 | pivot(decoy01) | 1 | 0.00 | Q margin=0.0 | — |
| 5 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=3.3 | — |
| 7 | subnet_discovery(internal) | 1 | 1.00 | Q margin=0.8 | — |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145458_q_learning_s23  strategy=q_learning  seed=23  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.20   0.20   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=107.8812 margin=69.9508
      scan_duration_ms=0
   2  host_discovery(dmz)          +2h   0.60   0.20   0.00     19.0      12
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=5.964 margin=5.964
      scan_duration_ms=0
   3  host_discovery(dmz)            —   0.60   0.20   0.00     -3.0      11
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   4  pivot(decoy01)             +1net   0.60   0.20   0.00     33.0       9
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
   5  host_discovery(dmz)            —   0.60   0.20   0.00     -3.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.60   0.20   0.00     33.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=3.3
   7  subnet_discovery(internal)     +1h   0.80   0.20   1.00      8.0       4 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.8 margin=0.8
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.80   0.20   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.80   0.20   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.80   0.20   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.80   0.20   1.00     14.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.20, reason=budget_exhausted
Critical discovered at step 7
```
