# Episode narrative: ep_20261209T150732_dqn_s11

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 11
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=7.5178 | — |
| 3 | host_discovery(corp) | 5 | 0.00 | Q margin=0.1234 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=3.8539 | — |
| 5 | service_scan(dmz) | 0 | 0.00 | Q margin=3.1733 | redundant |
| 6 | service_scan(dmz) | 0 | 0.00 | Q margin=3.1733 | redundant |
| 7 | service_scan(dmz) | 2 | 0.00 | Q margin=3.2311 | — |
| 8 | pivot(apex01) | 1 | 0.00 | Q margin=11.4814 | — |
| 9 | service_scan(sink) | 12 | 0.00 | Q margin=3.7606 | — |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=1.6273 | — |
| 11 | host_discovery(corp) | 0 | 0.00 | Q margin=6.1423 | redundant |

## ASCII summary

```
Episode: ep_20261209T150732_dqn_s11  strategy=dqn  seed=11  backend=stochastic_fixture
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
   3  host_discovery(corp)         +5h   0.45   0.20   0.00     49.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.45   0.20   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(dmz)              —   0.45   0.20   0.00     -5.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  service_scan(dmz)              —   0.45   0.20   0.00     -5.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(dmz)         +1h,+1s   0.50   0.25   0.00     12.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   8  pivot(apex01)              +1net   0.50   0.25   0.00     33.0       7
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(sink)        +6h,+6s   0.80   0.55   0.00     87.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.95   0.70   0.00     42.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.95   0.70   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.70, reason=budget_exhausted
```
