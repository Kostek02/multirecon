# Episode narrative: ep_20261209T150740_dqn_s75

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 75
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=18.0655 | — |
| 4 | subnet_discovery(corp) | 3 | 0.00 | Q margin=0.568 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=4.1995 | — |
| 6 | service_scan(sink) | 10 | 0.00 | Q margin=2.4626 | — |
| 7 | service_scan(corp) | 5 | 0.00 | Q margin=3.5009 | — |
| 8 | service_scan(ops) | 6 | 0.00 | Q margin=4.0568 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=16.5092 | — |
| 10 | service_scan(dc) | 2 | 1.00 | Q margin=0.3355 | — |
| 11 | host_discovery(dc) | 0 | 1.00 | Q margin=0.8188 | redundant |

## ASCII summary

```
Episode: ep_20261209T150740_dqn_s75  strategy=dqn  seed=75  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.25   0.25   0.00     72.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(corp)       +3h   0.40   0.25   0.00     28.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.40   0.25   0.00     33.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(sink)        +5h,+5s   0.65   0.50   0.00     72.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   7  service_scan(corp)        +1h,+4s   0.70   0.70   0.00     27.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   8  service_scan(ops)         +3h,+3s   0.85   0.85   0.00     42.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.85   0.85   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(dc)          +1h,+1s   0.90   0.90   1.00     12.0       1 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  11  host_discovery(dc)             —   0.90   0.90   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.90, reason=budget_exhausted
Critical discovered at step 10
```
