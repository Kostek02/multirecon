# Episode narrative: ep_20261209T145240_q_learning_s40

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 40
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=37.8223 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=37.803 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=37.8386 | — |
| 4 | host_discovery(internal) | 0 | 0.00 | Q margin=6.2906 | redundant |
| 5 | service_scan(internal) | 2 | 1.00 | Q margin=6.9768 | — |
| 6 | stop | 0 | 1.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T145240_q_learning_s40  strategy=q_learning  seed=40  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.75   0.75   0.00     12.0       7
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=41.103 margin=37.803
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       5
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=40.9812 margin=37.8386
   4  host_discovery(internal)       —   0.75   0.75   0.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=9.5426 margin=6.2906
      scan_duration_ms=0
   5  service_scan(internal)    +1h,+1s   1.00   1.00   1.00     12.0       1 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=7.7768 margin=6.9768
      scan_duration_ms=0
   6  stop                           —   1.00   1.00   1.00      0.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.3

Finished: 6 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 5
```
