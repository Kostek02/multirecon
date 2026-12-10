# Episode narrative: ep_20261209T150737_dqn_s46

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 46
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=15.2556 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=0.9641 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.2305 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=20.9863 | — |
| 6 | host_discovery(corp) | 5 | 0.00 | Q margin=2.9233 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=10.1096 | — |
| 8 | service_scan(corp) | 5 | 0.00 | Q margin=1.2924 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=3.0662 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=17.4652 | — |
| 11 | service_scan(dc) | 2 | 1.00 | Q margin=1.9234 | — |
| 12 | host_discovery(dc) | 0 | 1.00 | Q margin=1.5998 | redundant |

## ASCII summary

```
Episode: ep_20261209T150737_dqn_s46  strategy=dqn  seed=46  backend=stochastic_fixture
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
   6  host_discovery(corp)         +5h   0.80   0.50   0.00     49.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.80   0.50   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(corp)           +5s   0.80   0.75   0.00     22.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   9  service_scan(ops)         +3h,+3s   0.95   0.90   0.00     42.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.95   0.90   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(dc)          +1h,+1s   1.00   0.95   1.00     12.0       1 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  12  host_discovery(dc)             —   1.00   0.95   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.95, reason=budget_exhausted
Critical discovered at step 11
```
