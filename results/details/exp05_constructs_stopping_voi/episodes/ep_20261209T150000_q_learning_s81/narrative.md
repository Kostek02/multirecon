# Episode narrative: ep_20261209T150000_q_learning_s81

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Seed:** 81
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=40.8647 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=36.5591 | — |
| 3 | service_scan(internal) | 2 | 1.00 | Q margin=14.136 | — |
| 4 | subnet_discovery(internal) | 0 | 1.00 | Q margin=14.1947 | redundant |
| 5 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T150000_q_learning_s81  strategy=q_learning  seed=81  backend=stochastic_fixture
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
   3  service_scan(internal)    +1h,+1s   0.80   0.80   1.00     12.0       8 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=19.6461 margin=14.136
      scan_duration_ms=0
   4  subnet_discovery(internal)       —   0.80   0.80   1.00     -4.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=14.1947 margin=14.1947
      scan_duration_ms=0
   5  stop                           —   0.80   0.80   1.00      0.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2
      q_learning: Q=0.0 margin=0.0

Finished: 5 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 3
```
