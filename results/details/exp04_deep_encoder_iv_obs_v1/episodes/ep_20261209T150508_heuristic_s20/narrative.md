# Episode narrative: ep_20261209T150508_heuristic_s20

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Seed:** 20
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(apex01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 5 | 0.00 | R3 | cat=0.0 |
| 4 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.5 |
| 5 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.5 |
| 6 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.5 |
| 7 | host_discovery(corp) | 5 | 0.00 | R4 | cat=0.75 |
| 8 | pivot(bridge01) | 1 | 0.00 | R2 | cat=0.75 |
| 9 | host_discovery(ops) | 3 | 0.00 | R4 | cat=0.75 |
| 10 | pivot(relay01) | 1 | 0.00 | R2 | cat=0.75 |
| 11 | host_discovery(dc) | 1 | 1.00 | R4 | cat=0.75 |
| 12 | host_discovery(sink) | 6 | 1.00 | R4 | cat=0.75 |
| 13 | host_discovery(corp) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 14 | host_discovery(corp) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 15 | host_discovery(corp) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 16 | host_discovery(corp) | 0 | 1.00 | R6 | redundant, cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T150508_heuristic_s20  strategy=heuristic  seed=20  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +4h   0.20   0.00   0.00     39.0      25
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.00   0.00     33.0      23
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)         +1h,+4s   0.25   0.20   0.00     27.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.25   0.20   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   5  service_scan(dmz)              —   0.25   0.20   0.00     -5.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   6  service_scan(dmz)            +1s   0.25   0.25   0.00      2.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   7  host_discovery(corp)         +5h   0.50   0.25   0.00     49.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.50   0.25   0.00     33.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   9  host_discovery(ops)          +3h   0.65   0.25   0.00     29.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.65   0.25   0.00     33.0       6
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  11  host_discovery(dc)           +1h   0.70   0.25   1.00      9.0       5 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  12  host_discovery(sink)         +6h   1.00   0.25   1.00     59.0       4
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  13  host_discovery(corp)           —   1.00   0.25   1.00     -3.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  14  host_discovery(corp)           —   1.00   0.25   1.00     -3.0       2
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  15  host_discovery(corp)           —   1.00   0.25   1.00     -3.0       1
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  16  host_discovery(corp)           —   1.00   0.25   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 16 steps, critical=1.00, service=0.25, reason=budget_exhausted
Critical discovered at step 11
```
