# Episode narrative: ep_20261209T150531_dqn_s23

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=10.9653 | — |
| 3 | service_scan(corp) | 10 | 0.00 | Q margin=0.8503 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=7.6445 | — |
| 5 | service_scan(ops) | 6 | 0.00 | Q margin=3.6674 | — |
| 6 | pivot(relay01) | 1 | 0.00 | Q margin=2.5073 | — |
| 7 | service_scan(ops) | 0 | 0.00 | Q margin=0.6353 | redundant |
| 8 | service_scan(ops) | 0 | 0.00 | Q margin=0.6353 | redundant |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=0.6353 | redundant |
| 10 | subnet_discovery(ops) | 0 | 0.00 | Q margin=3.9902 | redundant |

## ASCII summary

```
Episode: ep_20261209T150531_dqn_s23  strategy=dqn  seed=23  backend=stochastic_fixture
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
   3  service_scan(corp)        +5h,+5s   0.40   0.40   0.00     72.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.40   0.40   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(ops)         +3h,+3s   0.55   0.55   0.00     42.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   6  pivot(relay01)             +1net   0.55   0.55   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(ops)              —   0.55   0.55   0.00     -5.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(ops)              —   0.55   0.55   0.00     -5.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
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
