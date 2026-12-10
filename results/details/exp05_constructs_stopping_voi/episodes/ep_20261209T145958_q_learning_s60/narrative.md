# Episode narrative: ep_20261209T145958_q_learning_s60

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Seed:** 60
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=40.8647 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=36.5591 | — |
| 3 | service_scan(internal) | 0 | 0.00 | Q margin=14.136 | redundant |
| 4 | service_scan(internal) | 2 | 1.00 | Q margin=16.1333 | — |
| 5 | subnet_discovery(internal) | 2 | 1.00 | Q margin=12.3098 | — |
| 6 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145958_q_learning_s60  strategy=q_learning  seed=60  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.60   0.60   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=76.7428 margin=40.8647
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.60   0.60   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=50.0405 margin=36.5591
   3  service_scan(internal)         —   0.60   0.60   0.00     -5.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=19.6461 margin=14.136
      scan_duration_ms=0
   4  service_scan(internal)    +1h,+1s   0.80   0.80   1.00     12.0       5 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=19.2284 margin=16.1333
      scan_duration_ms=0
   5  subnet_discovery(internal)  +1h,+1s   1.00   1.00   1.00     13.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=12.4333 margin=12.3098
      scan_duration_ms=0
   6  host_discovery(dmz)            —   1.00   1.00   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   1.00   1.00   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   1.00   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 8 steps, critical=1.00, service=1.00, reason=budget_exhausted
Critical discovered at step 4
```
