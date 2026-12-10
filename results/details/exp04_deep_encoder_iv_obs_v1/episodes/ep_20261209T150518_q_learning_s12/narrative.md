# Episode narrative: ep_20261209T150518_q_learning_s12

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 12
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=98.5225 | — |
| 5 | subnet_discovery(corp) | 5 | 0.00 | Q margin=67.742 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=67.8364 | — |
| 7 | host_discovery(ops) | 2 | 0.00 | Q margin=43.8861 | — |
| 8 | service_scan(ops) | 2 | 0.00 | Q margin=23.1869 | — |
| 9 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150518_q_learning_s12  strategy=q_learning  seed=12  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.25   0.25   0.00     72.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=183.92 margin=90.0449
   3  service_scan(sink)        +6h,+6s   0.55   0.55   0.00     87.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=12
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.55   0.55   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=117.4838 margin=98.5225
   5  subnet_discovery(corp)       +5h   0.80   0.55   0.00     48.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.80   0.55   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=77.6258 margin=67.8364
   7  host_discovery(ops)          +2h   0.90   0.55   0.00     19.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=52.4551 margin=43.8861
      scan_duration_ms=0
   8  service_scan(ops)         +1h,+1s   0.95   0.60   0.00     12.0       8
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=26.282 margin=23.1869
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       7
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       6
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       5
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       2
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       1
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.95   0.60   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 16 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
