# Episode narrative: ep_20261209T150737_dqn_s48

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 48
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=15.8756 | — |
| 4 | subnet_discovery(corp) | 3 | 0.00 | Q margin=0.568 | — |
| 5 | subnet_discovery(corp) | 2 | 0.00 | Q margin=0.3359 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=4.3808 | — |
| 7 | service_scan(sink) | 12 | 0.00 | Q margin=3.0991 | — |
| 8 | service_scan(corp) | 5 | 0.00 | Q margin=3.4071 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=3.7706 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=16.332 | — |
| 11 | host_discovery(dc) | 1 | 1.00 | Q margin=0.2495 | — |
| 12 | host_discovery(dc) | 0 | 1.00 | Q margin=5.5935 | redundant |

## ASCII summary

```
Episode: ep_20261209T150737_dqn_s48  strategy=dqn  seed=48  backend=stochastic_fixture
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
   4  subnet_discovery(corp)       +3h   0.35   0.20   0.00     28.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  subnet_discovery(corp)       +2h   0.45   0.20   0.00     18.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.45   0.20   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +6h,+6s   0.75   0.50   0.00     87.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  service_scan(corp)           +5s   0.75   0.75   0.00     22.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   9  service_scan(ops)         +3h,+3s   0.90   0.90   0.00     42.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.90   0.90   0.00     33.0       2
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(dc)           +1h   0.95   0.90   1.00      9.0       1 *crit*
      valid_actions=11
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
  12  host_discovery(dc)             —   0.95   0.90   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.90, reason=budget_exhausted
Critical discovered at step 11
```
