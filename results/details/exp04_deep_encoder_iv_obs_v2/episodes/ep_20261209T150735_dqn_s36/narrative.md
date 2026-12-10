# Episode narrative: ep_20261209T150735_dqn_s36

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 36
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=3.8322 | — |
| 2 | service_scan(dmz) | 8 | 0.00 | Q margin=3.1736 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=1.5694 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=17.9014 | — |
| 5 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.4105 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=4.759 | — |
| 7 | service_scan(sink) | 10 | 0.00 | Q margin=3.1222 | — |
| 8 | service_scan(corp) | 3 | 0.00 | Q margin=0.1743 | — |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=2.7939 | redundant |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=3.0719 | — |

## ASCII summary

```
Episode: ep_20261209T150735_dqn_s36  strategy=dqn  seed=36  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.05   0.05   0.00     12.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  service_scan(dmz)         +4h,+4s   0.25   0.25   0.00     57.0      20
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   3  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      18
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   4  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  subnet_discovery(corp)       +4h   0.45   0.25   0.00     38.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.45   0.25   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +5h,+5s   0.70   0.50   0.00     72.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   8  service_scan(corp)           +3s   0.70   0.65   0.00     12.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   9  service_scan(ops)              —   0.70   0.65   0.00     -5.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.85   0.80   0.00     42.0       0
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.80, reason=budget_exhausted
```
