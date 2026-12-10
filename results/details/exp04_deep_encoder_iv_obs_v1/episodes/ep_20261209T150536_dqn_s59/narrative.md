# Episode narrative: ep_20261209T150536_dqn_s59

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 59
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=10.9653 | — |
| 3 | service_scan(corp) | 0 | 0.00 | Q margin=0.8503 | redundant |
| 4 | service_scan(corp) | 10 | 0.00 | Q margin=0.8503 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=7.6445 | — |
| 6 | service_scan(ops) | 0 | 0.00 | Q margin=3.6674 | redundant |
| 7 | service_scan(ops) | 6 | 0.00 | Q margin=3.6674 | — |
| 8 | pivot(relay01) | 1 | 0.00 | Q margin=2.5073 | — |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=0.6353 | redundant |
| 10 | subnet_discovery(ops) | 0 | 0.00 | Q margin=3.9902 | redundant |

## ASCII summary

```
Episode: ep_20261209T150536_dqn_s59  strategy=dqn  seed=59  backend=stochastic_fixture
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
   3  service_scan(corp)             —   0.15   0.15   0.00     -5.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  service_scan(corp)        +5h,+5s   0.40   0.40   0.00     72.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.40   0.40   0.00     33.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(ops)              —   0.40   0.40   0.00     -5.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(ops)         +3h,+3s   0.55   0.55   0.00     42.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   8  pivot(relay01)             +1net   0.55   0.55   0.00     33.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(ops)              —   0.55   0.55   0.00     -5.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  subnet_discovery(ops)          —   0.55   0.55   0.00     -4.0       0
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.55, reason=budget_exhausted
```
