# Episode narrative: ep_20261209T145237_q_learning_s8

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 8
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=37.8223 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=37.803 | redundant |
| 3 | subnet_discovery(dmz) | 1 | 0.00 | Q margin=0.4051 | — |
| 4 | service_scan(dmz) | 1 | 0.00 | Q margin=2.2055 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=6.27 | — |

## ASCII summary

```
Episode: ep_20261209T145237_q_learning_s8  strategy=q_learning  seed=8  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       7
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=41.103 margin=37.803
      scan_duration_ms=0
   3  subnet_discovery(dmz)        +1h   0.75   0.50   0.00      8.0       5
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=1.7157 margin=0.4051
      scan_duration_ms=0
   4  service_scan(dmz)            +1s   0.75   0.75   0.00      2.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=2.2055 margin=2.2055
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.27 margin=6.27

Finished: 5 steps, critical=0.00, service=0.75, reason=budget_exhausted
```
