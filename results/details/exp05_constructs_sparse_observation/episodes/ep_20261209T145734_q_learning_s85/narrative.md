# Episode narrative: ep_20261209T145734_q_learning_s85

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 85
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=25.8246 | — |
| 2 | subnet_discovery(dmz) | 0 | 0.00 | Q margin=11.1946 | redundant |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=24.923 | — |
| 4 | service_scan(dmz) | 0 | 0.00 | Q margin=8.84 | redundant |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=1.9 | — |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 8 | host_discovery(internal) | 1 | 1.00 | Q margin=0.0 | — |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145734_q_learning_s85  strategy=q_learning  seed=85  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  subnet_discovery(dmz)          —   0.25   0.25   0.00     -4.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=14.4946 margin=11.1946
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.25   0.25   0.00     33.0       9
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=24.923 margin=24.923
   4  service_scan(dmz)              —   0.25   0.25   0.00     -5.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=9.64 margin=8.84
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   0.50   0.25   0.00      9.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=1.9 margin=1.9
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.50   0.25   0.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)          +1h   0.75   0.25   0.00      9.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(internal)     +1h   1.00   0.25   1.00      9.0       2 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.25   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.25   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 10 steps, critical=1.00, service=0.25, reason=budget_exhausted
Critical discovered at step 8
```
