# Episode narrative: ep_20261209T150531_dqn_s22

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=11.9451 | — |
| 3 | service_scan(sink) | 6 | 0.00 | Q margin=4.1376 | — |
| 4 | service_scan(dmz) | 0 | 0.00 | Q margin=5.875 | redundant |
| 5 | service_scan(dmz) | 2 | 0.00 | Q margin=5.875 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=4.2909 | — |
| 7 | service_scan(corp) | 6 | 0.00 | Q margin=3.3101 | — |
| 8 | service_scan(corp) | 4 | 0.00 | Q margin=6.4533 | — |
| 9 | pivot(bridge01) | 1 | 0.00 | Q margin=10.1554 | — |
| 10 | subnet_discovery(ops) | 3 | 0.00 | Q margin=3.4988 | — |

## ASCII summary

```
Episode: ep_20261209T150531_dqn_s22  strategy=dqn  seed=22  backend=stochastic_fixture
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
   3  service_scan(sink)        +3h,+3s   0.35   0.35   0.00     42.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(dmz)              —   0.35   0.35   0.00     -5.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  service_scan(dmz)         +1h,+1s   0.40   0.40   0.00     12.0      12
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      10
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(corp)        +3h,+3s   0.55   0.55   0.00     42.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   8  service_scan(corp)        +2h,+2s   0.65   0.65   0.00     27.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  pivot(bridge01)            +1net   0.65   0.65   0.00     33.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
  10  subnet_discovery(ops)        +3h   0.80   0.65   0.00     28.0       0
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.65, reason=budget_exhausted
```
