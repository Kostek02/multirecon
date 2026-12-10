# Episode narrative: ep_20261209T145734_q_learning_s92

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 92
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=25.8246 | redundant |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=19.336 | redundant |
| 3 | host_discovery(dmz) | 0 | 0.00 | Q margin=5.859 | redundant |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 5 | host_discovery(dmz) | 2 | 0.00 | Q margin=0.0 | unseen_state |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=3.4474 | — |
| 7 | service_scan(internal) | 0 | 0.00 | Q margin=2.5968 | redundant |
| 8 | host_discovery(internal) | 1 | 1.00 | Q margin=0.0 | — |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145734_q_learning_s92  strategy=q_learning  seed=92  backend=stochastic_fixture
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
   3  host_discovery(dmz)            —   0.00   0.00   0.00     -3.0       9
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=5.859 margin=5.859
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.25   0.00   0.00      9.0       8
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   5  host_discovery(dmz)          +2h   0.75   0.00   0.00     19.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.75   0.00   0.00     33.0       5
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.4474 margin=3.4474
   7  service_scan(internal)         —   0.75   0.00   0.00     -5.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=2.5968 margin=2.5968
      scan_duration_ms=0
   8  host_discovery(internal)     +1h   1.00   0.00   1.00      9.0       1 *crit*
      valid_actions=5
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.00   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 9 steps, critical=1.00, service=0.00, reason=budget_exhausted
Critical discovered at step 8
```
