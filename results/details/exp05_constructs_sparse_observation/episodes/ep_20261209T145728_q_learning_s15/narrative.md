# Episode narrative: ep_20261209T145728_q_learning_s15

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 15
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=25.8246 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=18.4699 | redundant |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=4.7264 | redundant |
| 4 | subnet_discovery(dmz) | 1 | 0.00 | Q margin=4.9274 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=9.0285 | — |
| 6 | host_discovery(internal) | 0 | 0.00 | Q margin=1.71 | redundant |
| 7 | host_discovery(internal) | 0 | 0.00 | Q margin=0.9 | redundant |
| 8 | host_discovery(internal) | 1 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T145728_q_learning_s15  strategy=q_learning  seed=15  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.50   0.50   0.00     -5.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=20.1095 margin=18.4699
      scan_duration_ms=0
   3  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=5.8399 margin=4.7264
      scan_duration_ms=0
   4  subnet_discovery(dmz)        +1h   0.75   0.50   0.00      8.0       5
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=4.9274 margin=4.9274
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.75   0.50   0.00     33.0       3
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=9.0285 margin=9.0285
   6  host_discovery(internal)       —   0.75   0.50   0.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.71 margin=1.71
      scan_duration_ms=0
   7  host_discovery(internal)       —   0.75   0.50   0.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   8  host_discovery(internal)     +1h   1.00   0.50   1.00      9.0       0 *crit*
      valid_actions=3
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 8 steps, critical=1.00, service=0.50, reason=budget_exhausted
Critical discovered at step 8
```
