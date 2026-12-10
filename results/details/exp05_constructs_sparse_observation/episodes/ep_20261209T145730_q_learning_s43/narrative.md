# Episode narrative: ep_20261209T145730_q_learning_s43

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 43
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=25.8246 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=34.0237 | — |
| 3 | service_scan(internal) | 2 | 1.00 | Q margin=6.71 | — |
| 4 | host_discovery(dmz) | 0 | 1.00 | Q margin=5.1394 | redundant |
| 5 | host_discovery(dmz) | 1 | 1.00 | Q margin=1.729 | — |
| 6 | service_scan(dmz) | 1 | 1.00 | Q margin=0.513 | — |
| 7 | host_discovery(internal) | 0 | 1.00 | Q margin=0.96 | redundant |
| 8 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T145730_q_learning_s43  strategy=q_learning  seed=43  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=36.3972 margin=34.0237
   3  service_scan(internal)    +1h,+1s   0.75   0.75   1.00     12.0       8 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=7.359 margin=6.71
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.75   0.75   1.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=5.1394 margin=5.1394
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   1.00   0.75   1.00      9.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=1.729 margin=1.729
      scan_duration_ms=0
   6  service_scan(dmz)            +1s   1.00   1.00   1.00      2.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.513 margin=0.513
      scan_duration_ms=0
   7  host_discovery(internal)       —   1.00   1.00   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.96 margin=0.96
      scan_duration_ms=0
   8  stop                           —   1.00   1.00   1.00      0.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=5
      q_learning: Q=0.0 margin=0.0

Finished: 8 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 3
```
