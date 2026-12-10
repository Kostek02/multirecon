# Episode narrative: ep_20261209T145231_heuristic_s36

- **Strategy:** heuristic
- **Scenario:** budget_pressure_v1
- **Seed:** 36
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 0 | 0.00 | R4 | redundant, cat=0.0 |
| 2 | host_discovery(dmz) | 1 | 0.00 | R4 | cat=0.0 |
| 3 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.0 |
| 4 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |
| 5 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |
| 6 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |
| 7 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |
| 8 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |
| 9 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |
| 10 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |
| 11 | host_discovery(dmz) | 0 | 0.00 | R6 | redundant, cat=0.0 |

## ASCII summary

```
Episode: ep_20261209T145231_heuristic_s36  strategy=heuristic  seed=36  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)            —   0.00   0.00   0.00     -3.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   2  host_discovery(dmz)          +1h   0.25   0.00   0.00      9.0      11
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   3  service_scan(dmz)              —   0.25   0.00   0.00     -5.0       8
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   5  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       6
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       5
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       4
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       3
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       2
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       0
      valid_actions=2
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.00, reason=budget_exhausted
```
