# Episode narrative: ep_20261209T145733_q_learning_s75

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 75
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=25.8246 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=35.3093 | — |
| 3 | service_scan(internal) | 2 | 1.00 | Q margin=4.2668 | — |
| 4 | host_discovery(dmz) | 0 | 1.00 | Q margin=1.7682 | redundant |
| 5 | host_discovery(dmz) | 0 | 1.00 | Q margin=1.374 | redundant |
| 6 | service_scan(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 1 | 1.00 | Q margin=0.0 | unseen_state |
| 9 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0 | redundant |

## ASCII summary

```
Episode: ep_20261209T145733_q_learning_s75  strategy=q_learning  seed=75  backend=stochastic_fixture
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
      q_learning: Q=37.1497 margin=35.3093
   3  service_scan(internal)    +1h,+1s   0.75   0.75   1.00     12.0       8 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=5.3644 margin=4.2668
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.75   0.75   1.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.7682 margin=1.7682
      scan_duration_ms=0
   5  host_discovery(dmz)            —   0.75   0.75   1.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.374 margin=1.374
      scan_duration_ms=0
   6  service_scan(dmz)              —   0.75   0.75   1.00     -5.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.75   0.75   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)          +1h   1.00   0.75   1.00      9.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 9 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 3
```
