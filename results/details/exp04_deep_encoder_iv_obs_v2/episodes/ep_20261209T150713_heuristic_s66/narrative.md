# Episode narrative: ep_20261209T150713_heuristic_s66

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Seed:** 66
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(apex01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 4 | service_scan(dmz) | 5 | 0.00 | R3 | cat=0.0 |
| 5 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.75 |
| 6 | host_discovery(corp) | 3 | 0.00 | R4 | cat=0.75 |
| 7 | service_scan(corp) | 5 | 0.00 | R3 | cat=0.75 |
| 8 | host_discovery(sink) | 6 | 0.00 | R4 | cat=0.75 |
| 9 | service_scan(sink) | 6 | 0.00 | R3 | cat=0.75 |
| 10 | host_discovery(corp) | 1 | 0.00 | R7 | cat=0.75 |
| 11 | pivot(bridge01) | 1 | 0.00 | R2 | cat=0.75 |
| 12 | host_discovery(ops) | 2 | 0.00 | R4 | cat=0.75 |
| 13 | pivot(relay01) | 1 | 0.00 | R2 | cat=0.75 |
| 14 | host_discovery(dc) | 1 | 1.00 | R4 | cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T150713_heuristic_s66  strategy=heuristic  seed=66  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +4h   0.20   0.00   0.00     39.0      25
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.00   0.00     33.0      23
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  pivot(jump01)              +1net   0.20   0.00   0.00     33.0      21
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   4  service_scan(dmz)         +1h,+4s   0.25   0.20   0.00     27.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   5  service_scan(dmz)            +1s   0.25   0.25   0.00      2.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(corp)         +3h   0.40   0.25   0.00     29.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   7  service_scan(corp)        +1h,+4s   0.45   0.45   0.00     27.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(sink)         +6h   0.75   0.45   0.00     59.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
   9  service_scan(sink)           +6s   0.75   0.75   0.00     27.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
  10  host_discovery(corp)         +1h   0.80   0.75   0.00      9.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R7
      scan_duration_ms=0
  11  pivot(bridge01)            +1net   0.80   0.75   0.00     33.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  12  host_discovery(ops)          +2h   0.90   0.75   0.00     19.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
  13  pivot(relay01)             +1net   0.90   0.75   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  14  host_discovery(dc)           +1h   0.95   0.75   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0

Finished: 14 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 14
```
