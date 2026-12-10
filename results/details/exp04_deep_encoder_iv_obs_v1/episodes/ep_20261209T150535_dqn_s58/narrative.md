# Episode narrative: ep_20261209T150535_dqn_s58

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 58
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=11.9451 | — |
| 3 | service_scan(sink) | 6 | 0.00 | Q margin=4.1376 | — |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=5.875 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=4.2909 | — |
| 6 | service_scan(corp) | 8 | 0.00 | Q margin=3.3101 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=8.3316 | — |
| 8 | service_scan(ops) | 6 | 0.00 | Q margin=0.6376 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=16.7942 | — |
| 10 | service_scan(ops) | 0 | 0.00 | Q margin=0.1703 | redundant |

## ASCII summary

```
Episode: ep_20261209T150535_dqn_s58  strategy=dqn  seed=58  backend=stochastic_fixture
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
   4  service_scan(dmz)         +1h,+1s   0.40   0.40   0.00     12.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(corp)        +4h,+4s   0.60   0.60   0.00     57.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.60   0.60   0.00     33.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(ops)         +3h,+3s   0.75   0.75   0.00     42.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.75   0.75   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(ops)              —   0.75   0.75   0.00     -5.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.75, reason=budget_exhausted
```
