# Episode narrative: ep_20261209T150735_dqn_s31

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 31
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=3.8322 | redundant |
| 2 | service_scan(dmz) | 10 | 0.00 | Q margin=3.8322 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=1.5694 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=17.9014 | — |
| 5 | subnet_discovery(corp) | 5 | 0.00 | Q margin=0.4105 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=4.6289 | — |
| 7 | service_scan(sink) | 10 | 0.00 | Q margin=3.8763 | — |
| 8 | service_scan(ops) | 6 | 0.00 | Q margin=1.5193 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=5.8533 | — |
| 10 | service_scan(corp) | 4 | 0.00 | Q margin=2.6069 | — |
| 11 | host_discovery(dc) | 1 | 1.00 | Q margin=6.8213 | — |

## ASCII summary

```
Episode: ep_20261209T150735_dqn_s31  strategy=dqn  seed=31  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   2  service_scan(dmz)         +5h,+5s   0.25   0.25   0.00     72.0      20
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   3  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      18
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   4  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  subnet_discovery(corp)       +5h   0.50   0.25   0.00     48.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.50   0.25   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +5h,+5s   0.75   0.50   0.00     72.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   8  service_scan(ops)         +3h,+3s   0.90   0.65   0.00     42.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.90   0.65   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(corp)           +4s   0.90   0.85   0.00     17.0       1
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  11  host_discovery(dc)           +1h   0.95   0.85   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.85, reason=budget_exhausted
Critical discovered at step 11
```
