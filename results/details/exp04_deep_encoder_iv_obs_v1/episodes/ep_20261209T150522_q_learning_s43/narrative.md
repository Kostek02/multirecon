# Episode narrative: ep_20261209T150522_q_learning_s43

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 43
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 10 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=102.9919 | — |
| 5 | service_scan(sink) | 2 | 0.00 | Q margin=84.4991 | — |
| 6 | subnet_discovery(corp) | 5 | 0.00 | Q margin=67.742 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=67.8364 | — |
| 8 | host_discovery(ops) | 2 | 0.00 | Q margin=43.8861 | — |
| 9 | service_scan(ops) | 2 | 0.00 | Q margin=23.1869 | — |
| 10 | host_discovery(ops) | 0 | 0.00 | Q margin=8.9288 | redundant |
| 11 | host_discovery(ops) | 1 | 0.00 | Q margin=8.9288 | — |
| 12 | pivot(relay01) | 1 | 0.00 | Q margin=26.8026 | — |
| 13 | host_discovery(dc) | 1 | 1.00 | Q margin=6.05 | — |

## ASCII summary

```
Episode: ep_20261209T150522_q_learning_s43  strategy=q_learning  seed=43  backend=stochastic_fixture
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
   5  service_scan(sink)        +1h,+1s   0.55   0.55   0.00     12.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=94.4816 margin=84.4991
      scan_duration_ms=0
   6  subnet_discovery(corp)       +5h   0.80   0.55   0.00     48.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.80   0.55   0.00     33.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=77.6258 margin=67.8364
   8  host_discovery(ops)          +2h   0.90   0.55   0.00     19.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=52.4551 margin=43.8861
      scan_duration_ms=0
   9  service_scan(ops)            +2s   0.90   0.65   0.00      7.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=26.282 margin=23.1869
      scan_duration_ms=0
  10  host_discovery(ops)            —   0.90   0.65   0.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=8.9288 margin=8.9288
      scan_duration_ms=0
  11  host_discovery(ops)          +1h   0.95   0.65   0.00      9.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=8.9288 margin=8.9288
      scan_duration_ms=0
  12  pivot(relay01)             +1net   0.95   0.65   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=26.8026 margin=26.8026
  13  host_discovery(dc)           +1h   1.00   0.65   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=6.05 margin=6.05
      scan_duration_ms=0

Finished: 13 steps, critical=1.00, service=0.65, reason=budget_exhausted
Critical discovered at step 13
```
