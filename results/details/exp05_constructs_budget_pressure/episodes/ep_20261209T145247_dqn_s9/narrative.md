# Episode narrative: ep_20261209T145247_dqn_s9

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Seed:** 9
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=6.0491 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=5.1237 | — |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=3.3177 | — |
| 4 | subnet_discovery(internal) | 1 | 1.00 | Q margin=0.2642 | — |
| 5 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0975 | redundant |
| 6 | host_discovery(internal) | 0 | 1.00 | Q margin=0.1024 | redundant |
| 7 | stop | 0 | 1.00 | Q margin=0.2617 | — |

## ASCII summary

```
Episode: ep_20261209T145247_dqn_s9  strategy=dqn  seed=9  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     42.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(dmz)         +1h,+1s   0.75   0.75   0.00     27.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  subnet_discovery(internal)     +1h   1.00   0.75   1.00      8.0       3 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   5  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  stop                           —   1.00   0.75   1.00      0.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=3

Finished: 7 steps, critical=1.00, service=0.75, reason=stop
Critical discovered at step 4
```
