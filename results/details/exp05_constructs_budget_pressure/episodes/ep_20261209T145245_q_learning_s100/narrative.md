# Episode narrative: ep_20261209T145245_q_learning_s100

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 100
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=37.8223 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=32.7952 | — |
| 3 | service_scan(internal) | 2 | 1.00 | Q margin=9.6187 | — |
| 4 | stop | 0 | 1.00 | Q margin=0.4 | — |

## ASCII summary

```
Episode: ep_20261209T145245_q_learning_s100  strategy=q_learning  seed=100  backend=stochastic_fixture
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
   3  service_scan(internal)    +1h,+1s   1.00   1.00   1.00     12.0       5 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=10.5187 margin=9.6187
      scan_duration_ms=0
   4  stop                           —   1.00   1.00   1.00      0.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.4

Finished: 4 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 3
```
