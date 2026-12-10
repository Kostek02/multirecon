# Episode narrative: ep_20261209T150517_heuristic_s96

- **Strategy:** heuristic
- **Scenario:** deep_chain_v1
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(apex01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 4 | service_scan(dmz) | 6 | 0.00 | R3 | cat=0.0 |
| 5 | host_discovery(corp) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 6 | host_discovery(corp) | 4 | 0.00 | R4 | cat=0.75 |
| 7 | pivot(bridge01) | 1 | 0.00 | R2 | cat=0.75 |
| 8 | service_scan(corp) | 6 | 0.00 | R3 | cat=0.75 |
| 9 | host_discovery(ops) | 2 | 0.00 | R4 | cat=0.75 |
| 10 | pivot(relay01) | 1 | 0.00 | R2 | cat=0.75 |
| 11 | host_discovery(dc) | 1 | 1.00 | R4 | cat=0.75 |
| 12 | host_discovery(sink) | 6 | 1.00 | R4 | cat=0.75 |
| 13 | host_discovery(dc) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 14 | host_discovery(dc) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 15 | host_discovery(dc) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 16 | host_discovery(dc) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 17 | host_discovery(dc) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 18 | host_discovery(dc) | 0 | 1.00 | R6 | redundant, cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T150517_heuristic_s96  strategy=heuristic  seed=96  backend=stochastic_fixture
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
   4  service_scan(dmz)         +1h,+5s   0.25   0.25   0.00     32.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   5  host_discovery(corp)           —   0.25   0.25   0.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   6  host_discovery(corp)         +4h   0.45   0.25   0.00     39.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.45   0.25   0.00     33.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   8  service_scan(corp)        +1h,+5s   0.50   0.50   0.00     32.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   9  host_discovery(ops)          +2h   0.60   0.50   0.00     19.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.60   0.50   0.00     33.0       8
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  11  host_discovery(dc)           +1h   0.65   0.50   1.00      9.0       7 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  12  host_discovery(sink)         +6h   0.95   0.50   1.00     59.0       6
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  13  host_discovery(dc)             —   0.95   0.50   1.00     -3.0       5
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  14  host_discovery(dc)             —   0.95   0.50   1.00     -3.0       4
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  15  host_discovery(dc)             —   0.95   0.50   1.00     -3.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  16  host_discovery(dc)             —   0.95   0.50   1.00     -3.0       2
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  17  host_discovery(dc)             —   0.95   0.50   1.00     -3.0       1
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  18  host_discovery(dc)             —   0.95   0.50   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 18 steps, critical=1.00, service=0.50, reason=budget_exhausted
Critical discovered at step 11
```
