# Episode narrative: ep_20261209T150000_q_learning_s83

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Seed:** 83
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=40.8647 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=1.5135 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=9.2622 | — |
| 4 | service_scan(internal) | 2 | 1.00 | Q margin=3.252 | — |
| 5 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T150000_q_learning_s83  strategy=q_learning  seed=83  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=76.7428 margin=40.8647
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.60   0.60   0.00     12.0      10
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=1.5135 margin=1.5135
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.60   0.60   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=9.2622 margin=9.2622
   4  service_scan(internal)    +1h,+1s   0.80   0.80   1.00     12.0       5 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=3.252 margin=3.252
      scan_duration_ms=0
   5  stop                           —   0.80   0.80   1.00      0.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 5 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 4
```
