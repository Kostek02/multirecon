# Episode narrative: ep_20261209T145726_heuristic_s97

- **Strategy:** heuristic
- **Scenario:** sparse_observation_v1
- **Seed:** 97
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 1 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(internal) | 1 | 1.00 | R4 | cat=0.3333 |
| 5 | service_scan(internal) | 0 | 1.00 | R3 | redundant, cat=0.3333 |
| 6 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 7 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 8 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 9 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 10 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.3333 |
| 11 | host_discovery(internal) | 0 | 1.00 | R6 | redundant, cat=0.3333 |

## ASCII summary

```
Episode: ep_20261209T145726_heuristic_s97  strategy=heuristic  seed=97  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +1h   0.25   0.00   0.00      9.0      15
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.25   0.00   0.00     33.0      13
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)            +1s   0.25   0.25   0.00      2.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(internal)     +1h   0.50   0.25   1.00      9.0       9 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(internal)         —   0.50   0.25   1.00     -5.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(internal)       —   0.50   0.25   1.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   7  host_discovery(internal)       —   0.50   0.25   1.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   8  host_discovery(internal)       —   0.50   0.25   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   9  host_discovery(internal)       —   0.50   0.25   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  10  host_discovery(internal)       —   0.50   0.25   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  11  host_discovery(internal)       —   0.50   0.25   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.25, reason=budget_exhausted
Critical discovered at step 4
```
