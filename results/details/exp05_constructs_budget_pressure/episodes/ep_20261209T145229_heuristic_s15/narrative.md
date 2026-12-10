# Episode narrative: ep_20261209T145229_heuristic_s15

- **Strategy:** heuristic
- **Scenario:** budget_pressure_v1
- **Seed:** 15
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 1 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 2 | 0.00 | R3 | cat=0.0 |
| 3 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.3333 |
| 4 | host_discovery(internal) | 0 | 0.00 | R4 | redundant, cat=0.3333 |
| 5 | host_discovery(internal) | 1 | 1.00 | R4 | cat=0.3333 |
| 6 | host_discovery(dmz) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 7 | host_discovery(dmz) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 8 | host_discovery(dmz) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 9 | host_discovery(dmz) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 10 | host_discovery(dmz) | 0 | 1.00 | R6 | redundant, cat=0.3333 |

## ASCII summary

```
Episode: ep_20261209T145229_heuristic_s15  strategy=heuristic  seed=15  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +1h   0.25   0.00   0.00      9.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.50   0.25   0.00     12.0       9
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.25   0.00     33.0       7
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   4  host_discovery(internal)       —   0.50   0.25   0.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   5  host_discovery(internal)     +1h   0.75   0.25   1.00      9.0       5 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.75   0.25   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 10 steps, critical=1.00, service=0.25, reason=budget_exhausted
Critical discovered at step 5
```
