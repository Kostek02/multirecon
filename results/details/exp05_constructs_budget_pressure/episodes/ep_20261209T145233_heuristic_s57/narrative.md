# Episode narrative: ep_20261209T145233_heuristic_s57

- **Strategy:** heuristic
- **Scenario:** budget_pressure_v1
- **Seed:** 57
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 1 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 3 | 0.00 | R3 | cat=0.3333 |
| 3 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 4 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 5 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 6 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 7 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 8 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 9 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 10 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |
| 11 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.3333 |

## ASCII summary

```
Episode: ep_20261209T145233_heuristic_s57  strategy=heuristic  seed=57  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +1h   0.25   0.00   0.00     24.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+2s   0.50   0.50   0.00     17.0       9
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   3  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       8
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   5  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       6
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       5
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       4
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       3
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       2
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       0
      valid_actions=2
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.50, reason=budget_exhausted
```
