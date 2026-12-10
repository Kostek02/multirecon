# Episode narrative: ep_20261209T150208_heuristic_s44

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Seed:** 44
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 3 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.0 |
| 3 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(corp) | 4 | 0.00 | R4 | cat=0.5 |
| 5 | service_scan(corp) | 4 | 0.00 | R3 | cat=0.5 |
| 6 | service_scan(corp) | 1 | 0.00 | R3 | cat=0.75 |
| 7 | host_discovery(ops) | 4 | 0.00 | R4 | cat=0.75 |
| 8 | service_scan(ops) | 4 | 0.00 | R3 | cat=0.75 |
| 9 | pivot(bastion01) | 1 | 0.00 | R2 | cat=0.75 |
| 10 | host_discovery(secure) | 4 | 1.00 | R4 | cat=0.75 |
| 11 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 12 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 13 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 14 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 15 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 16 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 17 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 18 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 19 | host_discovery(secure) | 0 | 1.00 | R6 | redundant, cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T150208_heuristic_s44  strategy=heuristic  seed=44  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +3h   0.19   0.00   0.00     29.0      29
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.19   0.00   0.00     -5.0      26
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   3  service_scan(dmz)         +3s,+1net   0.19   0.19   0.00     27.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(corp)         +4h   0.44   0.19   0.00     39.0      22
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(corp)        +3s,+1net   0.44   0.38   0.00     27.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   6  service_scan(corp)           +1s   0.44   0.44   0.00      2.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   7  host_discovery(ops)          +4h   0.69   0.44   0.00     39.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   8  service_scan(ops)            +4s   0.69   0.69   0.00     17.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   9  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  10  host_discovery(secure)       +4h   0.94   0.69   1.00     39.0       9 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
  11  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  12  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  13  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  14  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  15  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  16  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  17  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  18  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  19  host_discovery(secure)         —   0.94   0.69   1.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 19 steps, critical=1.00, service=0.69, reason=budget_exhausted
Critical discovered at step 10
```
