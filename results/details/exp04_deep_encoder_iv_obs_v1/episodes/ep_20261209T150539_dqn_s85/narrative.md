# Episode narrative: ep_20261209T150539_dqn_s85

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 85
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=11.9451 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=4.1376 | — |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=4.0957 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=8.7706 | — |
| 6 | service_scan(corp) | 8 | 0.00 | Q margin=6.4533 | — |
| 7 | service_scan(corp) | 2 | 0.00 | Q margin=1.6807 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=12.0318 | — |
| 9 | service_scan(ops) | 4 | 0.00 | Q margin=0.4246 | — |
| 10 | subnet_discovery(ops) | 1 | 0.00 | Q margin=1.2557 | — |

## ASCII summary

```
Episode: ep_20261209T150539_dqn_s85  strategy=dqn  seed=85  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(sink)        +6h,+6s   0.50   0.50   0.00     87.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   4  service_scan(dmz)         +1h,+1s   0.55   0.55   0.00     12.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.55   0.55   0.00     33.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(corp)        +4h,+4s   0.75   0.75   0.00     57.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   7  service_scan(corp)        +1h,+1s   0.80   0.80   0.00     12.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.80   0.80   0.00     33.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(ops)         +2h,+2s   0.90   0.90   0.00     27.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  subnet_discovery(ops)        +1h   0.95   0.90   0.00      8.0       0
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.90, reason=budget_exhausted
```
