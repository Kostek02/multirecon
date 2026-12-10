# Episode narrative: ep_20261209T145252_dqn_s58

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Seed:** 58
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=6.0491 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=5.1237 | — |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=3.3177 | redundant |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=3.2405 | — |
| 5 | subnet_discovery(internal) | 1 | 1.00 | Q margin=0.3818 | — |

## ASCII summary

```
Episode: ep_20261209T145252_dqn_s58  strategy=dqn  seed=58  backend=stochastic_fixture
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
   3  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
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
