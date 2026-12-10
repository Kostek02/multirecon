# Episode narrative: ep_20261209T150738_dqn_s57

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 57
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=15.8756 | — |
| 4 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.568 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=4.3159 | — |
| 6 | service_scan(sink) | 12 | 0.00 | Q margin=2.7833 | — |
| 7 | service_scan(corp) | 6 | 0.00 | Q margin=2.3801 | — |
| 8 | service_scan(ops) | 4 | 0.00 | Q margin=4.0771 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=5.9775 | — |
| 10 | service_scan(ops) | 2 | 0.00 | Q margin=1.3356 | — |
| 11 | host_discovery(dc) | 1 | 1.00 | Q margin=5.8323 | — |

## ASCII summary

```
Episode: ep_20261209T150738_dqn_s57  strategy=dqn  seed=57  backend=stochastic_fixture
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
   7  service_scan(corp)        +1h,+5s   0.75   0.75   0.00     32.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   8  service_scan(ops)         +2h,+2s   0.85   0.85   0.00     27.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.85   0.85   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(ops)         +1h,+1s   0.90   0.90   0.00     12.0       1
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  host_discovery(dc)           +1h   0.95   0.90   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.90, reason=budget_exhausted
Critical discovered at step 11
```
