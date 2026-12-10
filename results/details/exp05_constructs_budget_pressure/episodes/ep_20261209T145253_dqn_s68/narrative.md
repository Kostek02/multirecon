# Episode narrative: ep_20261209T145253_dqn_s68

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=6.0491 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=1.736 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=6.665 | — |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=3.4714 | — |
| 5 | subnet_discovery(internal) | 1 | 1.00 | Q margin=0.436 | — |

## ASCII summary

```
Episode: ep_20261209T145253_dqn_s68  strategy=dqn  seed=68  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0       7
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       5
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(dmz)         +1h,+1s   0.75   0.75   0.00     12.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  subnet_discovery(internal)     +1h   1.00   0.75   1.00      8.0       0 *crit*
      valid_actions=5
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 5 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 5
```
