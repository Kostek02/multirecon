# Episode narrative: ep_20261209T150734_dqn_s27

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 27
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=7.5178 | — |
| 3 | host_discovery(corp) | 4 | 0.00 | Q margin=0.1234 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=4.0507 | — |
| 5 | service_scan(dmz) | 2 | 0.00 | Q margin=2.8948 | — |
| 6 | pivot(apex01) | 1 | 0.00 | Q margin=12.0474 | — |
| 7 | service_scan(sink) | 0 | 0.00 | Q margin=2.9479 | redundant |
| 8 | service_scan(sink) | 12 | 0.00 | Q margin=3.6361 | — |
| 9 | service_scan(corp) | 5 | 0.00 | Q margin=0.4319 | — |
| 10 | service_scan(ops) | 4 | 0.00 | Q margin=3.4257 | — |
| 11 | host_discovery(ops) | 1 | 0.00 | Q margin=1.3546 | — |

## ASCII summary

```
Episode: ep_20261209T150734_dqn_s27  strategy=dqn  seed=27  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(corp)         +4h   0.40   0.20   0.00     39.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.40   0.20   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(dmz)         +1h,+1s   0.45   0.25   0.00     12.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(apex01)              +1net   0.45   0.25   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)             —   0.45   0.25   0.00     -5.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(sink)        +6h,+6s   0.75   0.55   0.00     87.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   9  service_scan(corp)        +1h,+4s   0.80   0.75   0.00     27.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  10  service_scan(ops)         +2h,+2s   0.90   0.85   0.00     27.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  11  host_discovery(ops)          +1h   0.95   0.85   0.00      9.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.85, reason=budget_exhausted
```
