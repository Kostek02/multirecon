# Episode narrative: ep_20261209T150742_dqn_s95

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 95
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=3.1656 | — |
| 3 | host_discovery(corp) | 5 | 0.00 | Q margin=0.1317 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=3.2601 | — |
| 5 | service_scan(dmz) | 4 | 0.00 | Q margin=3.0439 | — |
| 6 | pivot(apex01) | 1 | 0.00 | Q margin=12.3394 | — |
| 7 | service_scan(sink) | 12 | 0.00 | Q margin=3.8888 | — |
| 8 | service_scan(corp) | 5 | 0.00 | Q margin=2.0948 | — |
| 9 | service_scan(ops) | 4 | 0.00 | Q margin=3.2704 | — |
| 10 | service_scan(ops) | 2 | 0.00 | Q margin=2.7989 | — |
| 11 | host_discovery(sink) | 0 | 0.00 | Q margin=1.3697 | redundant |

## ASCII summary

```
Episode: ep_20261209T150742_dqn_s95  strategy=dqn  seed=95  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.15   0.15   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(corp)         +5h   0.40   0.15   0.00     49.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.40   0.15   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(dmz)         +2h,+2s   0.50   0.25   0.00     27.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  pivot(apex01)              +1net   0.50   0.25   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +6h,+6s   0.80   0.55   0.00     87.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  service_scan(corp)           +5s   0.80   0.80   0.00     22.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   9  service_scan(ops)         +2h,+2s   0.90   0.90   0.00     27.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(ops)         +1h,+1s   0.95   0.95   0.00     12.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  host_discovery(sink)           —   0.95   0.95   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.95, reason=budget_exhausted
```
