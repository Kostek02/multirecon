# Episode narrative: ep_20261209T145733_q_learning_s74

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 74
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=25.8246 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=35.6311 | — |
| 3 | service_scan(internal) | 0 | 0.00 | Q margin=3.1875 | redundant |
| 4 | service_scan(internal) | 2 | 1.00 | Q margin=3.8947 | — |
| 5 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T145733_q_learning_s74  strategy=q_learning  seed=74  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.75   0.75   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.75   0.75   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=35.6311 margin=35.6311
   3  service_scan(internal)         —   0.75   0.75   0.00     -5.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=4.7075 margin=3.1875
      scan_duration_ms=0
   4  service_scan(internal)    +1h,+1s   1.00   1.00   1.00     12.0       5 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=4.6947 margin=3.8947
      scan_duration_ms=0
   5  stop                           —   1.00   1.00   1.00      0.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 5 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 4
```
