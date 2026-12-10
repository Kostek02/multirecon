# Episode narrative: ep_20261209T150515_heuristic_s78

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Seed:** 78
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 6 | 0.00 | R3 | cat=0.0 |
| 4 | pivot(apex01) | 1 | 0.00 | R2 | cat=0.75 |
| 5 | host_discovery(corp) | 4 | 0.00 | R4 | cat=0.75 |
| 6 | pivot(bridge01) | 1 | 0.00 | R2 | cat=0.75 |
| 7 | service_scan(corp) | 5 | 0.00 | R3 | cat=0.75 |
| 8 | service_scan(corp) | 0 | 0.00 | R3 | redundant, cat=0.75 |
| 9 | host_discovery(ops) | 1 | 0.00 | R4 | cat=0.75 |
| 10 | host_discovery(sink) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 11 | host_discovery(sink) | 6 | 0.00 | R4 | cat=0.75 |
| 12 | host_discovery(corp) | 0 | 0.00 | R6 | redundant, cat=0.75 |
| 13 | host_discovery(corp) | 0 | 0.00 | R6 | redundant, cat=0.75 |
| 14 | host_discovery(corp) | 0 | 0.00 | R6 | redundant, cat=0.75 |
| 15 | host_discovery(corp) | 0 | 0.00 | R6 | redundant, cat=0.75 |
| 16 | host_discovery(corp) | 0 | 0.00 | R6 | redundant, cat=0.75 |
| 17 | host_discovery(corp) | 0 | 0.00 | R6 | redundant, cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T150515_heuristic_s78  strategy=heuristic  seed=78  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +4h   0.20   0.00   0.00     39.0      25
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.20   0.00   0.00     33.0      23
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)         +1h,+5s   0.25   0.25   0.00     32.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   4  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   5  host_discovery(corp)         +4h   0.45   0.25   0.00     39.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.45   0.25   0.00     33.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   7  service_scan(corp)        +1h,+4s   0.50   0.45   0.00     27.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   8  service_scan(corp)             —   0.50   0.45   0.00     -5.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   9  host_discovery(ops)          +1h   0.55   0.45   0.00      9.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  10  host_discovery(sink)           —   0.55   0.45   0.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
  11  host_discovery(sink)         +6h   0.85   0.45   0.00     59.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.85   0.45   0.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.85   0.45   0.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.85   0.45   0.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.85   0.45   0.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.85   0.45   0.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.85   0.45   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 17 steps, critical=0.00, service=0.45, reason=budget_exhausted
```
