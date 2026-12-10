# Episode narrative: ep_20261209T150534_dqn_s42

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 42
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=2.493 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=9.5229 | — |
| 4 | service_scan(corp) | 10 | 0.00 | Q margin=8.7117 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=7.2142 | — |
| 6 | service_scan(ops) | 6 | 0.00 | Q margin=2.7575 | — |
| 7 | pivot(relay01) | 1 | 0.00 | Q margin=16.2406 | — |
| 8 | subnet_discovery(ops) | 0 | 0.00 | Q margin=0.0433 | redundant |
| 9 | subnet_discovery(ops) | 0 | 0.00 | Q margin=0.0433 | redundant |
| 10 | subnet_discovery(ops) | 0 | 0.00 | Q margin=0.0433 | redundant |
| 11 | subnet_discovery(ops) | 0 | 0.00 | Q margin=0.0433 | redundant |
| 12 | host_discovery(ops) | 0 | 0.00 | Q margin=0.1039 | redundant |

## ASCII summary

```
Episode: ep_20261209T150534_dqn_s42  strategy=dqn  seed=42  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.25   0.25   0.00     72.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(corp)        +5h,+5s   0.50   0.50   0.00     72.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.50   0.50   0.00     33.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(ops)         +3h,+3s   0.65   0.65   0.00     42.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   7  pivot(relay01)             +1net   0.65   0.65   0.00     33.0       9
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
   8  subnet_discovery(ops)          —   0.65   0.65   0.00     -4.0       7
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  subnet_discovery(ops)          —   0.65   0.65   0.00     -4.0       5
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  subnet_discovery(ops)          —   0.65   0.65   0.00     -4.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  subnet_discovery(ops)          —   0.65   0.65   0.00     -4.0       1
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(ops)            —   0.65   0.65   0.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 12 steps, critical=0.00, service=0.65, reason=budget_exhausted
```
