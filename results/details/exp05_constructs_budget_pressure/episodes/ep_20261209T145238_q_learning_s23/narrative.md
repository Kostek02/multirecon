# Episode narrative: ep_20261209T145238_q_learning_s23

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=37.8223 | — |
| 2 | subnet_discovery(dmz) | 1 | 0.00 | Q margin=2.9966 | — |
| 3 | service_scan(dmz) | 3 | 0.00 | Q margin=4.6832 | — |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 5 | subnet_discovery(dmz) | 0 | 0.00 | Q margin=0.3017 | redundant |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=8.943 | — |

## ASCII summary

```
Episode: ep_20261209T145238_q_learning_s23  strategy=q_learning  seed=23  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  subnet_discovery(dmz)        +1h   0.50   0.25   0.00      8.0       8
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=2.9966 margin=2.9966
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+2s   0.75   0.75   0.00     32.0       5
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=4.6832 margin=4.6832
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       4
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   5  subnet_discovery(dmz)          —   0.75   0.75   0.00     -4.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.3017 margin=0.3017
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=8.943 margin=8.943

Finished: 6 steps, critical=0.00, service=0.75, reason=budget_exhausted
```
