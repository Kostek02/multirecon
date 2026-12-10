# Episode narrative: ep_20261209T145729_q_learning_s34

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 34
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=25.8246 | redundant |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=19.336 | — |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=1.793 | — |
| 4 | service_scan(dmz) | 1 | 0.00 | Q margin=1.1377 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=6.3697 | — |
| 6 | service_scan(internal) | 0 | 0.00 | Q margin=0.0 | redundant |
| 7 | stop | 0 | 0.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T145729_q_learning_s34  strategy=q_learning  seed=34  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=23.6525 margin=19.336
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.75   0.50   0.00      9.0       9
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=1.793 margin=1.793
      scan_duration_ms=0
   4  service_scan(dmz)            +1s   0.75   0.75   0.00      2.0       6
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=1.1377 margin=1.1377
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       4
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.3697 margin=6.3697
   6  service_scan(internal)         —   0.75   0.75   0.00     -5.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  stop                           —   0.75   0.75   0.00      0.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.0 margin=0.3

Finished: 7 steps, critical=0.00, service=0.75, reason=stop
```
