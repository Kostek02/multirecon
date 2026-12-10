# Episode narrative: ep_20261209T150532_dqn_s34

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 34
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=10.2273 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=4.7236 | — |
| 4 | service_scan(dmz) | 4 | 0.00 | Q margin=4.7675 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=8.7706 | — |
| 6 | service_scan(corp) | 10 | 0.00 | Q margin=6.4533 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=12.0318 | — |
| 8 | service_scan(ops) | 6 | 0.00 | Q margin=0.4246 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=10.0095 | — |
| 10 | service_scan(ops) | 0 | 0.00 | Q margin=0.1347 | redundant |

## ASCII summary

```
Episode: ep_20261209T150532_dqn_s34  strategy=dqn  seed=34  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.15   0.15   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(sink)        +6h,+6s   0.45   0.45   0.00     87.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   4  service_scan(dmz)         +2h,+2s   0.55   0.55   0.00     27.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.55   0.55   0.00     33.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(corp)        +5h,+5s   0.80   0.80   0.00     72.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.80   0.80   0.00     33.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(ops)         +3h,+3s   0.95   0.95   0.00     42.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.95   0.95   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(ops)              —   0.95   0.95   0.00     -5.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.95, reason=budget_exhausted
```
