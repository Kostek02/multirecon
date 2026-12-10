# Episode narrative: ep_20261209T150713_heuristic_s68

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 3 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(apex01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 3 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(sink) | 6 | 0.00 | R4 | cat=0.75 |
| 5 | service_scan(sink) | 5 | 0.00 | R3 | cat=0.75 |
| 6 | service_scan(sink) | 0 | 0.00 | R3 | redundant, cat=0.75 |
| 7 | service_scan(sink) | 1 | 0.00 | R3 | cat=0.75 |
| 8 | host_discovery(dmz) | 2 | 0.00 | R7 | cat=0.75 |
| 9 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.75 |
| 10 | host_discovery(corp) | 5 | 0.00 | R4 | cat=0.75 |
| 11 | pivot(bridge01) | 1 | 0.00 | R2 | cat=0.75 |
| 12 | host_discovery(ops) | 3 | 0.00 | R4 | cat=0.75 |
| 13 | pivot(relay01) | 1 | 0.00 | R2 | cat=0.75 |
| 14 | host_discovery(dc) | 1 | 1.00 | R4 | cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T150713_heuristic_s68  strategy=heuristic  seed=68  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +3h   0.15   0.00   0.00     29.0      25
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.15   0.00   0.00     33.0      23
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)            +3s   0.15   0.15   0.00     12.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(sink)         +6h   0.45   0.15   0.00     59.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(sink)           +5s   0.45   0.40   0.00     22.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   6  service_scan(sink)             —   0.45   0.40   0.00     -5.0      13
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   7  service_scan(sink)           +1s   0.45   0.45   0.00      2.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(dmz)          +2h   0.55   0.45   0.00     19.0       9
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R7
      scan_duration_ms=0
   9  pivot(jump01)              +1net   0.55   0.45   0.00     33.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  10  host_discovery(corp)         +5h   0.80   0.45   0.00     49.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
  11  pivot(bridge01)            +1net   0.80   0.45   0.00     33.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  12  host_discovery(ops)          +3h   0.95   0.45   0.00     29.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
  13  pivot(relay01)             +1net   0.95   0.45   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  14  host_discovery(dc)           +1h   1.00   0.45   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0

Finished: 14 steps, critical=1.00, service=0.45, reason=budget_exhausted
Critical discovered at step 14
```
