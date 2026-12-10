# Episode narrative: ep_20261209T150735_dqn_s33

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 33
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=16.9517 | — |
| 4 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.5679 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=4.583 | — |
| 6 | service_scan(sink) | 12 | 0.00 | Q margin=2.1919 | — |
| 7 | service_scan(corp) | 5 | 0.00 | Q margin=3.3048 | — |
| 8 | service_scan(ops) | 4 | 0.00 | Q margin=4.1317 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=11.4767 | — |
| 10 | service_scan(dc) | 2 | 1.00 | Q margin=1.7303 | — |
| 11 | host_discovery(ops) | 1 | 1.00 | Q margin=3.0773 | — |

## ASCII summary

```
Episode: ep_20261209T150735_dqn_s33  strategy=dqn  seed=33  backend=stochastic_fixture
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
   6  service_scan(sink)        +6h,+6s   0.70   0.50   0.00     87.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  service_scan(corp)        +1h,+4s   0.75   0.70   0.00     27.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   8  service_scan(ops)         +2h,+2s   0.85   0.80   0.00     27.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.85   0.80   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(dc)          +1h,+1s   0.90   0.85   1.00     12.0       1 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  11  host_discovery(ops)          +1h   0.95   0.85   1.00      9.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.85, reason=budget_exhausted
Critical discovered at step 10
```
