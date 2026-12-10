# Episode narrative: ep_20261209T145242_q_learning_s68

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=37.8223 | — |
| 2 | host_discovery(dmz) | 1 | 0.00 | Q margin=3.1101 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=0.0 | — |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 5 | subnet_discovery(internal) | 1 | 1.00 | Q margin=0.8 | — |
| 6 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145242_q_learning_s68  strategy=q_learning  seed=68  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  host_discovery(dmz)          +1h   0.50   0.25   0.00      9.0       9
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.1101 margin=3.1101
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.25   0.00     33.0       7
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
   4  host_discovery(dmz)            —   0.50   0.25   0.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   5  subnet_discovery(internal)     +1h   0.75   0.25   1.00      8.0       4 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.8 margin=0.8
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 9 steps, critical=1.00, service=0.25, reason=budget_exhausted
Critical discovered at step 5
```
