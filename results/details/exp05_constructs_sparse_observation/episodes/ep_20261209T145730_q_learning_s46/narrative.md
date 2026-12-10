# Episode narrative: ep_20261209T145730_q_learning_s46

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 46
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=25.8246 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=19.5426 | — |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=4.7264 | redundant |
| 4 | subnet_discovery(dmz) | 0 | 0.00 | Q margin=4.9274 | redundant |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.9 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=3.3 | — |
| 7 | host_discovery(internal) | 1 | 1.00 | Q margin=0.9 | — |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145730_q_learning_s46  strategy=q_learning  seed=46  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=23.3681 margin=19.5426
      scan_duration_ms=0
   3  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=5.8399 margin=4.7264
      scan_duration_ms=0
   4  subnet_discovery(dmz)          —   0.50   0.50   0.00     -4.0       5
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=4.9274 margin=4.9274
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   0.75   0.50   0.00      9.0       4
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.75   0.50   0.00     33.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=3.3
   7  host_discovery(internal)     +1h   1.00   0.50   1.00      9.0       1 *crit*
      valid_actions=5
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.50   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 8 steps, critical=1.00, service=0.50, reason=budget_exhausted
Critical discovered at step 7
```
