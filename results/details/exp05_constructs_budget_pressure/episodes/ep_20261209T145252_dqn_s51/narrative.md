# Episode narrative: ep_20261209T145252_dqn_s51

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Seed:** 51
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=6.0491 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=6.4487 | — |
| 3 | service_scan(internal) | 0 | 0.00 | Q margin=0.9579 | redundant |
| 4 | subnet_discovery(internal) | 1 | 1.00 | Q margin=0.3151 | — |
| 5 | stop | 0 | 1.00 | Q margin=0.5065 | — |

## ASCII summary

```
Episode: ep_20261209T145252_dqn_s51  strategy=dqn  seed=51  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.75   0.75   0.00     42.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(internal)         —   0.75   0.75   0.00     -5.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  subnet_discovery(internal)     +1h   1.00   0.75   1.00      8.0       3 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   5  stop                           —   1.00   0.75   1.00      0.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 5 steps, critical=1.00, service=0.75, reason=stop
Critical discovered at step 4
```
