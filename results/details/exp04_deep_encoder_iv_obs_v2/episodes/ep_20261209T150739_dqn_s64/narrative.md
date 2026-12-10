# Episode narrative: ep_20261209T150739_dqn_s64

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 64
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=10.332 | — |
| 3 | service_scan(sink) | 10 | 0.00 | Q margin=1.4523 | — |
| 4 | host_discovery(dmz) | 2 | 0.00 | Q margin=2.2112 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=20.8416 | — |
| 6 | host_discovery(corp) | 5 | 0.00 | Q margin=2.0114 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=16.8041 | — |
| 8 | service_scan(ops) | 6 | 0.00 | Q margin=3.1102 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=7.4258 | — |
| 10 | service_scan(sink) | 2 | 0.00 | Q margin=1.4198 | — |
| 11 | service_scan(corp) | 3 | 0.00 | Q margin=3.4808 | — |
| 12 | host_discovery(dc) | 1 | 1.00 | Q margin=5.3324 | — |

## ASCII summary

```
Episode: ep_20261209T150739_dqn_s64  strategy=dqn  seed=64  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.15   0.15   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(sink)        +5h,+5s   0.40   0.40   0.00     72.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   4  host_discovery(dmz)          +2h   0.50   0.40   0.00     19.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.50   0.40   0.00     33.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(corp)         +5h   0.75   0.40   0.00     49.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.75   0.40   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(ops)         +3h,+3s   0.90   0.55   0.00     42.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.90   0.55   0.00     33.0       7
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(sink)        +1h,+1s   0.95   0.60   0.00     12.0       4
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  service_scan(corp)           +3s   0.95   0.75   0.00     12.0       1
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  12  host_discovery(dc)           +1h   1.00   0.75   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 12
```
