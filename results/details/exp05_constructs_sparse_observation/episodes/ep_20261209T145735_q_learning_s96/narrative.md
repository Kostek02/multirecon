# Episode narrative: ep_20261209T145735_q_learning_s96

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=25.8246 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=34.0237 | — |
| 3 | service_scan(internal) | 0 | 0.00 | Q margin=6.71 | redundant |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.9 | — |
| 5 | host_discovery(internal) | 0 | 0.00 | Q margin=0.0 | redundant |
| 6 | host_discovery(internal) | 0 | 0.00 | Q margin=0.0 | redundant |
| 7 | host_discovery(internal) | 0 | 0.00 | Q margin=0.0 | redundant |
| 8 | host_discovery(internal) | 0 | 0.00 | Q margin=0.0 | redundant |
| 9 | host_discovery(internal) | 1 | 1.00 | Q margin=0.0 | — |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145735_q_learning_s96  strategy=q_learning  seed=96  backend=stochastic_fixture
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
   3  service_scan(internal)         —   0.50   0.50   0.00     12.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=7.359 margin=6.71
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.75   0.50   0.00      9.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   5  host_discovery(internal)       —   0.75   0.50   0.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(internal)       —   0.75   0.50   0.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(internal)       —   0.75   0.50   0.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(internal)       —   0.75   0.50   0.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(internal)     +1h   1.00   0.50   1.00      9.0       2 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.50   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   1.00   0.50   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.50, reason=budget_exhausted
Critical discovered at step 9
```
