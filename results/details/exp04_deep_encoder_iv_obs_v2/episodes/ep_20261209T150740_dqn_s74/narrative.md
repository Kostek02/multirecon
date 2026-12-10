# Episode narrative: ep_20261209T150740_dqn_s74

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 74
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=16.9517 | — |
| 4 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.5679 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=5.6661 | — |
| 6 | service_scan(sink) | 0 | 0.00 | Q margin=1.6431 | redundant |
| 7 | service_scan(sink) | 10 | 0.00 | Q margin=1.7217 | — |
| 8 | service_scan(corp) | 2 | 0.00 | Q margin=2.5263 | — |
| 9 | service_scan(corp) | 3 | 0.00 | Q margin=0.2949 | — |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=4.0372 | — |

## ASCII summary

```
Episode: ep_20261209T150740_dqn_s74  strategy=dqn  seed=74  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.20   0.20   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(corp)       +4h   0.40   0.20   0.00     38.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.40   0.20   0.00     33.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(sink)             —   0.40   0.20   0.00     -5.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(sink)        +5h,+5s   0.65   0.45   0.00     72.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   8  service_scan(corp)           +2s   0.65   0.55   0.00      7.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   9  service_scan(corp)        +1h,+2s   0.70   0.65   0.00     17.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.85   0.80   0.00     42.0       0
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.80, reason=budget_exhausted
```
