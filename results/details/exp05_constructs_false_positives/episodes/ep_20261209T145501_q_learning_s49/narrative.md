# Episode narrative: ep_20261209T145501_q_learning_s49

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Seed:** 49
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.9508 | — |
| 2 | pivot(decoy01) | 1 | 0.00 | Q margin=34.0286 | — |
| 3 | subnet_discovery(honeypot) | 1 | 0.00 | Q margin=15.5362 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=24.5837 | — |
| 5 | host_discovery(internal) | 1 | 1.00 | Q margin=2.7961 | — |
| 6 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145501_q_learning_s49  strategy=q_learning  seed=49  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.60   0.60   0.00     72.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=107.8812 margin=69.9508
      scan_duration_ms=0
   2  pivot(decoy01)             +1net   0.60   0.60   0.00     33.0      11
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=35.6718 margin=34.0286
   3  subnet_discovery(honeypot)     +1h   0.80   0.60   0.00      8.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=15.5362 margin=15.5362
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.80   0.60   0.00     33.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=24.5837 margin=24.5837
   5  host_discovery(internal)     +1h   1.00   0.60   1.00      9.0       6 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=5.4961 margin=2.7961
      scan_duration_ms=0
   6  host_discovery(dmz)            —   1.00   0.60   1.00     14.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.60, reason=budget_exhausted
Critical discovered at step 5
```
