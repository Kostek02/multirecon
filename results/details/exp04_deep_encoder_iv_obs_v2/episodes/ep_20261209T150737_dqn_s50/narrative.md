# Episode narrative: ep_20261209T150737_dqn_s50

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 50
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=16.9517 | — |
| 4 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.5679 | — |
| 5 | service_scan(sink) | 8 | 0.00 | Q margin=1.8341 | — |
| 6 | host_discovery(corp) | 1 | 0.00 | Q margin=2.4467 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=15.2684 | — |
| 8 | service_scan(ops) | 4 | 0.00 | Q margin=2.5529 | — |
| 9 | service_scan(ops) | 2 | 0.00 | Q margin=0.8354 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=6.4551 | — |
| 11 | service_scan(sink) | 2 | 0.00 | Q margin=1.6292 | — |

## ASCII summary

```
Episode: ep_20261209T150737_dqn_s50  strategy=dqn  seed=50  backend=stochastic_fixture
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
   5  service_scan(sink)        +4h,+4s   0.60   0.40   0.00     57.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   6  host_discovery(corp)         +1h   0.65   0.40   0.00      9.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.65   0.40   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(ops)         +2h,+2s   0.75   0.50   0.00     27.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  service_scan(ops)         +1h,+1s   0.80   0.55   0.00     12.0       5
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.80   0.55   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(sink)        +1h,+1s   0.85   0.60   0.00     12.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
