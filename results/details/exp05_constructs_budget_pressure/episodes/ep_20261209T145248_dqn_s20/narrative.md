# Episode narrative: ep_20261209T145248_dqn_s20

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Seed:** 20
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=6.0491 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=4.831 | — |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=3.5882 | — |
| 4 | subnet_discovery(internal) | 0 | 0.00 | Q margin=0.3151 | redundant |
| 5 | subnet_discovery(internal) | 0 | 0.00 | Q margin=0.4078 | redundant |
| 6 | host_discovery(internal) | 1 | 1.00 | Q margin=5.0402 | — |

## ASCII summary

```
Episode: ep_20261209T145248_dqn_s20  strategy=dqn  seed=20  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(dmz)         +1h,+1s   0.75   0.75   0.00     12.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  subnet_discovery(internal)       —   0.75   0.75   0.00     -4.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  subnet_discovery(internal)       —   0.75   0.75   0.00     -4.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(internal)     +1h   1.00   0.75   1.00      9.0       0 *crit*
      valid_actions=3
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 6 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 6
```
