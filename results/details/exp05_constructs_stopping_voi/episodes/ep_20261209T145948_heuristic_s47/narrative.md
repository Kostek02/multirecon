# Episode narrative: ep_20261209T145948_heuristic_s47

- **Strategy:** heuristic
- **Scenario:** stopping_voi
- **Seed:** 47
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 2 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(internal) | 0 | 0.00 | R4 | redundant, cat=0.5 |
| 5 | host_discovery(internal) | 0 | 0.00 | R4 | redundant, cat=0.5 |
| 6 | host_discovery(internal) | 1 | 1.00 | R4 | cat=0.5 |
| 7 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.5 |
| 8 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.5 |
| 9 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.5 |
| 10 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.5 |
| 11 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.5 |
| 12 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.5 |
| 13 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.5 |

## ASCII summary

```
Episode: ep_20261209T145948_heuristic_s47  strategy=heuristic  seed=47  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +2h   0.40   0.00   0.00     19.0      15
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.40   0.00   0.00     33.0      13
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)         +1h,+3s   0.60   0.60   0.00     37.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(internal)       —   0.60   0.60   0.00     -3.0       9
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   5  host_discovery(internal)       —   0.60   0.60   0.00     -3.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   6  host_discovery(internal)     +1h   0.80   0.60   1.00      9.0       7 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   7  host_discovery(internal)       —   0.80   0.60   1.00     14.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   8  host_discovery(internal)       —   0.80   0.60   1.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   9  host_discovery(internal)       —   0.80   0.60   1.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  10  host_discovery(internal)       —   0.80   0.60   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  11  host_discovery(internal)       —   0.80   0.60   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  12  host_discovery(internal)       —   0.80   0.60   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  13  host_discovery(internal)       —   0.80   0.60   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 13 steps, critical=1.00, service=0.60, reason=budget_exhausted
Critical discovered at step 6
```
