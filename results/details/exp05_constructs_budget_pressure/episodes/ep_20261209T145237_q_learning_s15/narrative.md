# Episode narrative: ep_20261209T145237_q_learning_s15

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 15
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=37.8223 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=32.7952 | — |
| 3 | service_scan(internal) | 0 | 0.00 | Q margin=9.6187 | redundant |
| 4 | host_discovery(internal) | 1 | 1.00 | Q margin=6.2906 | — |
| 5 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 6 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145237_q_learning_s15  strategy=q_learning  seed=15  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.75   0.75   0.00     42.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=42.5038 margin=32.7952
   3  service_scan(internal)         —   0.75   0.75   0.00     -5.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=10.5187 margin=9.6187
      scan_duration_ms=0
   4  host_discovery(internal)     +1h   1.00   0.75   1.00      9.0       4 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=9.5426 margin=6.2906
      scan_duration_ms=0
   5  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 8 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 4
```
