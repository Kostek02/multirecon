# Episode narrative: ep_20261209T150531_dqn_s20

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 20
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=11.9451 | — |
| 3 | service_scan(sink) | 10 | 0.00 | Q margin=4.1376 | — |
| 4 | service_scan(dmz) | 0 | 0.00 | Q margin=4.7675 | redundant |
| 5 | service_scan(dmz) | 2 | 0.00 | Q margin=4.7675 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=6.7607 | — |
| 7 | service_scan(corp) | 10 | 0.00 | Q margin=4.7693 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=11.9421 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=0.4448 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=12.3748 | — |

## ASCII summary

```
Episode: ep_20261209T150531_dqn_s20  strategy=dqn  seed=20  backend=stochastic_fixture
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
   4  service_scan(dmz)              —   0.45   0.45   0.00     -5.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0      12
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      10
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(corp)        +5h,+5s   0.75   0.75   0.00     72.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.75   0.75   0.00     33.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(ops)         +3h,+3s   0.90   0.90   0.00     42.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.90   0.90   0.00     33.0       0
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1

Finished: 10 steps, critical=0.00, service=0.90, reason=budget_exhausted
```
