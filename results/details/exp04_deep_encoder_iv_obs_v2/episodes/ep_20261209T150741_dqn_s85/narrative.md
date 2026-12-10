# Episode narrative: ep_20261209T150741_dqn_s85

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 85
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=15.2556 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=0.9641 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.2305 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=20.9863 | — |
| 6 | host_discovery(corp) | 4 | 0.00 | Q margin=2.9233 | — |
| 7 | host_discovery(corp) | 1 | 0.00 | Q margin=0.7365 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=10.5146 | — |
| 9 | service_scan(corp) | 4 | 0.00 | Q margin=0.2637 | — |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=2.7287 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=20.1168 | — |
| 12 | service_scan(dc) | 2 | 1.00 | Q margin=1.9649 | — |

## ASCII summary

```
Episode: ep_20261209T150741_dqn_s85  strategy=dqn  seed=85  backend=stochastic_fixture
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
   4  host_discovery(dmz)          +1h   0.55   0.50   0.00      9.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.55   0.50   0.00     33.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(corp)         +4h   0.75   0.50   0.00     39.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   7  host_discovery(corp)         +1h   0.80   0.50   0.00      9.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.80   0.50   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(corp)           +4s   0.80   0.70   0.00     17.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.95   0.85   0.00     42.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.95   0.85   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  12  service_scan(dc)          +1h,+1s   1.00   0.90   1.00     12.0       0 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.90, reason=budget_exhausted
Critical discovered at step 12
```
