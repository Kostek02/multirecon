# Episode narrative: ep_20261209T150734_dqn_s20

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 20
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=15.2556 | — |
| 3 | service_scan(sink) | 10 | 0.00 | Q margin=0.9641 | — |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=2.2318 | redundant |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.2318 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=20.7508 | — |
| 7 | host_discovery(corp) | 5 | 0.00 | Q margin=2.5395 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=8.2596 | — |
| 9 | service_scan(corp) | 5 | 0.00 | Q margin=3.3795 | — |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=3.1467 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=12.9305 | — |
| 12 | service_scan(dc) | 2 | 1.00 | Q margin=1.7394 | — |

## ASCII summary

```
Episode: ep_20261209T150734_dqn_s20  strategy=dqn  seed=20  backend=stochastic_fixture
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
   3  service_scan(sink)        +5h,+5s   0.45   0.45   0.00     72.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.45   0.45   0.00     -3.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   0.50   0.45   0.00      9.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.50   0.45   0.00     33.0      14
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  host_discovery(corp)         +5h   0.75   0.45   0.00     49.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.75   0.45   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(corp)           +5s   0.75   0.70   0.00     22.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.90   0.85   0.00     42.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.90   0.85   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  12  service_scan(dc)          +1h,+1s   0.95   0.90   1.00     12.0       0 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.90, reason=budget_exhausted
Critical discovered at step 12
```
