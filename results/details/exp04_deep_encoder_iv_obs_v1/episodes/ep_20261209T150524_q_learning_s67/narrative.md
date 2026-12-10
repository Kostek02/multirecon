# Episode narrative: ep_20261209T150524_q_learning_s67

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 67
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=53.5166 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 4 | service_scan(sink) | 8 | 0.00 | Q margin=111.8594 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=60.0373 | — |
| 6 | host_discovery(corp) | 4 | 0.00 | Q margin=36.2363 | — |
| 7 | host_discovery(corp) | 1 | 0.00 | Q margin=12.7848 | — |
| 8 | service_scan(corp) | 0 | 0.00 | Q margin=24.5514 | redundant |
| 9 | service_scan(corp) | 4 | 0.00 | Q margin=24.5514 | — |
| 10 | host_discovery(sink) | 1 | 0.00 | Q margin=4.1725 | — |
| 11 | pivot(bridge01) | 1 | 0.00 | Q margin=5.931 | — |
| 12 | host_discovery(ops) | 2 | 0.00 | Q margin=4.7675 | — |
| 13 | host_discovery(sink) | 0 | 0.00 | Q margin=3.2463 | redundant |

## ASCII summary

```
Episode: ep_20261209T150524_q_learning_s67  strategy=q_learning  seed=67  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.25   0.25   0.00     27.0      20
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=61.4813 margin=53.5166
      scan_duration_ms=0
   3  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      18
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=183.92 margin=90.0449
   4  service_scan(sink)        +4h,+4s   0.45   0.45   0.00     57.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.45   0.45   0.00     33.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=64.6681 margin=60.0373
   6  host_discovery(corp)         +4h   0.65   0.45   0.00     39.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=43.8447 margin=36.2363
      scan_duration_ms=0
   7  host_discovery(corp)         +1h   0.70   0.45   0.00      9.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=14.8983 margin=12.7848
      scan_duration_ms=0
   8  service_scan(corp)             —   0.70   0.45   0.00     -5.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=27.8514 margin=24.5514
      scan_duration_ms=0
   9  service_scan(corp)           +4s   0.70   0.65   0.00     17.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=27.8514 margin=24.5514
      scan_duration_ms=0
  10  host_discovery(sink)         +1h   0.75   0.65   0.00      9.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=7.4725 margin=4.1725
      scan_duration_ms=0
  11  pivot(bridge01)            +1net   0.75   0.65   0.00     33.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.5536 margin=5.931
  12  host_discovery(ops)          +2h   0.85   0.65   0.00     19.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=4.7675 margin=4.7675
      scan_duration_ms=0
  13  host_discovery(sink)           —   0.85   0.65   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=3.2463 margin=3.2463
      scan_duration_ms=0

Finished: 13 steps, critical=0.00, service=0.65, reason=budget_exhausted
```
