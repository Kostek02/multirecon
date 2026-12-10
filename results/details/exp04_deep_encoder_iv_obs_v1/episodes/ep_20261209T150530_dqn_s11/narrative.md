# Episode narrative: ep_20261209T150530_dqn_s11

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 11
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=11.4829 | — |
| 3 | service_scan(corp) | 10 | 0.00 | Q margin=6.1525 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=7.706 | — |
| 5 | service_scan(ops) | 2 | 0.00 | Q margin=3.6674 | — |
| 6 | service_scan(ops) | 4 | 0.00 | Q margin=1.6972 | — |
| 7 | pivot(relay01) | 1 | 0.00 | Q margin=8.1359 | — |
| 8 | service_scan(ops) | 0 | 0.00 | Q margin=0.6376 | redundant |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=0.6376 | redundant |
| 10 | subnet_discovery(ops) | 0 | 0.00 | Q margin=3.6622 | redundant |

## ASCII summary

```
Episode: ep_20261209T150530_dqn_s11  strategy=dqn  seed=11  backend=stochastic_fixture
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
   3  service_scan(corp)        +5h,+5s   0.45   0.45   0.00     72.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.45   0.45   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(ops)         +1h,+1s   0.50   0.50   0.00     12.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  service_scan(ops)         +2h,+2s   0.60   0.60   0.00     27.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   7  pivot(relay01)             +1net   0.60   0.60   0.00     33.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(ops)              —   0.60   0.60   0.00     -5.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(ops)              —   0.60   0.60   0.00     -5.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  subnet_discovery(ops)          —   0.60   0.60   0.00     -4.0       0
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
