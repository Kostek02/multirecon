# Episode narrative: ep_20261209T145728_q_learning_s20

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 20
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=25.8246 | redundant |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=19.336 | redundant |
| 3 | host_discovery(dmz) | 2 | 0.00 | Q margin=5.859 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=3.3 | — |
| 6 | service_scan(dmz) | 1 | 0.00 | Q margin=0.0 | — |
| 7 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145728_q_learning_s20  strategy=q_learning  seed=20  backend=stochastic_fixture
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
   3  host_discovery(dmz)          +2h   0.50   0.00   0.00     19.0       9
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=5.859 margin=5.859
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.75   0.00   0.00      9.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.75   0.00   0.00     33.0       6
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=3.3
   6  service_scan(dmz)            +1s   0.75   0.25   0.00      2.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.75   0.25   0.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.75   0.25   0.00     14.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.75   0.25   0.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 9 steps, critical=0.00, service=0.25, reason=budget_exhausted
```
