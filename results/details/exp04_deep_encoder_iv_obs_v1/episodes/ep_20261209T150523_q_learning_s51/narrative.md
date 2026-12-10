# Episode narrative: ep_20261209T150523_q_learning_s51

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 51
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 10 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=102.9919 | — |
| 5 | service_scan(sink) | 0 | 0.00 | Q margin=84.4991 | redundant |
| 6 | service_scan(sink) | 2 | 0.00 | Q margin=84.4991 | — |
| 7 | subnet_discovery(corp) | 3 | 0.00 | Q margin=67.742 | — |
| 8 | service_scan(corp) | 5 | 0.00 | Q margin=32.8024 | — |
| 9 | pivot(bridge01) | 1 | 0.00 | Q margin=12.1472 | — |
| 10 | host_discovery(ops) | 1 | 0.00 | Q margin=6.8622 | — |
| 11 | host_discovery(ops) | 2 | 0.00 | Q margin=7.3234 | — |
| 12 | host_discovery(ops) | 0 | 0.00 | Q margin=0.2359 | redundant |

## ASCII summary

```
Episode: ep_20261209T150523_q_learning_s51  strategy=q_learning  seed=51  backend=stochastic_fixture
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
   3  service_scan(sink)        +5h,+5s   0.50   0.50   0.00     72.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=10
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=115.4709 margin=102.9919
   5  service_scan(sink)             —   0.50   0.50   0.00     -5.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=94.4816 margin=84.4991
      scan_duration_ms=0
   6  service_scan(sink)        +1h,+1s   0.55   0.55   0.00     12.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=94.4816 margin=84.4991
      scan_duration_ms=0
   7  subnet_discovery(corp)       +3h   0.70   0.55   0.00     28.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   8  service_scan(corp)        +1h,+4s   0.75   0.75   0.00     27.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=41.961 margin=32.8024
      scan_duration_ms=0
   9  pivot(bridge01)            +1net   0.75   0.75   0.00     33.0       3
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=12.1472 margin=12.1472
  10  host_discovery(ops)          +1h   0.80   0.75   0.00      9.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=7.7812 margin=6.8622
      scan_duration_ms=0
  11  host_discovery(ops)          +2h   0.90   0.75   0.00     19.0       1
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=7.3234 margin=7.3234
      scan_duration_ms=0
  12  host_discovery(ops)            —   0.90   0.75   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.2359 margin=0.2359
      scan_duration_ms=0

Finished: 12 steps, critical=0.00, service=0.75, reason=budget_exhausted
```
