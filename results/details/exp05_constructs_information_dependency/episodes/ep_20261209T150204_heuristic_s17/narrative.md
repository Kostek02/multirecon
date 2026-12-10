# Episode narrative: ep_20261209T150204_heuristic_s17

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Seed:** 17
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 3 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 6 | 0.00 | R3 | cat=0.0 |
| 3 | host_discovery(corp) | 3 | 0.00 | R4 | cat=0.5 |
| 4 | service_scan(corp) | 5 | 0.00 | R3 | cat=0.5 |
| 5 | service_scan(corp) | 1 | 0.00 | R3 | cat=0.75 |
| 6 | host_discovery(ops) | 2 | 0.00 | R4 | cat=0.75 |
| 7 | service_scan(ops) | 4 | 0.00 | R3 | cat=0.75 |
| 8 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 9 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 10 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 11 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 12 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 13 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 14 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 15 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 16 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 17 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 18 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 19 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 20 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 21 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 22 | host_discovery(corp) | 0 | 0.00 | R7 | redundant, cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T150204_heuristic_s17  strategy=heuristic  seed=17  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +3h   0.19   0.00   0.00     29.0      29
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+4s,+1net   0.25   0.25   0.00     42.0      26
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   3  host_discovery(corp)         +3h   0.44   0.25   0.00     29.0      25
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   4  service_scan(corp)        +1h,+3s,+1net   0.50   0.44   0.00     37.0      22
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   5  service_scan(corp)           +1s   0.50   0.50   0.00      2.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(ops)          +2h   0.62   0.50   0.00     19.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   7  service_scan(ops)         +1h,+3s   0.69   0.69   0.00     22.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(corp)           —   0.69   0.69   0.00     -3.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.69   0.69   0.00     -3.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.69   0.69   0.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.69   0.69   0.00     -3.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.69   0.69   0.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  22  host_discovery(corp)           —   0.69   0.69   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0

Finished: 22 steps, critical=0.00, service=0.69, reason=budget_exhausted
```
