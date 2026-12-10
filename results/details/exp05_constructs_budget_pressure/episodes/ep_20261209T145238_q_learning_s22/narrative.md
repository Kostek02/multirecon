# Episode narrative: ep_20261209T145238_q_learning_s22

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=37.8223 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=36.8795 | — |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=12.8892 | redundant |
| 4 | service_scan(internal) | 2 | 1.00 | Q margin=1.2 | — |
| 5 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0 | redundant |
| 6 | stop | 0 | 1.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T145238_q_learning_s22  strategy=q_learning  seed=22  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=40.3276 margin=36.8795
   3  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=14.0892 margin=12.8892
      scan_duration_ms=0
   4  service_scan(internal)    +1h,+1s   0.75   0.75   1.00     12.0       2 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=1.2 margin=1.2
      scan_duration_ms=0
   5  host_discovery(internal)       —   0.75   0.75   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   6  stop                           —   0.75   0.75   1.00      0.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2
      q_learning: Q=0.0 margin=0.3

Finished: 6 steps, critical=1.00, service=0.75, reason=stop
Critical discovered at step 4
```
