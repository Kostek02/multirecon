# Episode narrative: ep_20261209T145727_q_learning_s14

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 14
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=25.8246 | redundant |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=19.336 | — |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=4.6719 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.9 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=0.0 | — |
| 6 | service_scan(dmz) | 0 | 0.00 | Q margin=2.1092 | redundant |
| 7 | host_discovery(internal) | 1 | 1.00 | Q margin=1.71 | — |

## ASCII summary

```
Episode: ep_20261209T145727_q_learning_s14  strategy=q_learning  seed=14  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=23.6525 margin=19.336
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=4.6719 margin=4.6719
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.75   0.50   0.00      9.0       6
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.75   0.50   0.00     33.0       4
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
   6  service_scan(dmz)              —   0.75   0.50   0.00     -5.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=2.1092 margin=2.1092
      scan_duration_ms=0
   7  host_discovery(internal)     +1h   1.00   0.50   1.00      9.0       0 *crit*
      valid_actions=3
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=1.71 margin=1.71
      scan_duration_ms=0

Finished: 7 steps, critical=1.00, service=0.50, reason=budget_exhausted
Critical discovered at step 7
```
