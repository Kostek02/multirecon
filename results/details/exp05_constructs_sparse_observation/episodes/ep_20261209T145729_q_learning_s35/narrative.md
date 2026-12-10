# Episode narrative: ep_20261209T145729_q_learning_s35

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 35
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=25.8246 | redundant |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=19.336 | redundant |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=5.859 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.9 | — |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.9 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=3.4474 | — |
| 7 | service_scan(internal) | 2 | 1.00 | Q margin=2.5968 | — |
| 8 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T145729_q_learning_s35  strategy=q_learning  seed=35  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=23.6525 margin=19.336
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.25   0.00   0.00      9.0       9
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=5.859 margin=5.859
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.50   0.00   0.00      9.0       8
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   0.75   0.00   0.00      9.0       7
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.75   0.00   0.00     33.0       5
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.4474 margin=3.4474
   7  service_scan(internal)    +1h,+1s   1.00   0.25   1.00     12.0       2 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=2.5968 margin=2.5968
      scan_duration_ms=0
   8  stop                           —   1.00   0.25   1.00      0.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 8 steps, critical=1.00, service=0.25, reason=stop
Critical discovered at step 7
```
