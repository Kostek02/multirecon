# Episode narrative: ep_20261209T150528_q_learning_s100

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 100
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 8 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=60.0373 | — |
| 5 | host_discovery(corp) | 5 | 0.00 | Q margin=36.2363 | — |
| 6 | service_scan(corp) | 3 | 0.00 | Q margin=24.5514 | — |
| 7 | host_discovery(sink) | 2 | 0.00 | Q margin=1.9 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=3.3 | — |
| 9 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150528_q_learning_s100  strategy=q_learning  seed=100  backend=stochastic_fixture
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
   3  service_scan(sink)        +4h,+4s   0.45   0.45   0.00     57.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.45   0.45   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=64.6681 margin=60.0373
   5  host_discovery(corp)         +5h   0.70   0.45   0.00     49.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=43.8447 margin=36.2363
      scan_duration_ms=0
   6  service_scan(corp)           +3s   0.70   0.60   0.00     12.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=27.8514 margin=24.5514
      scan_duration_ms=0
   7  host_discovery(sink)         +2h   0.80   0.60   0.00     19.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=1.9 margin=1.9
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.80   0.60   0.00     33.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=3.3
   9  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.80   0.60   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 17 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
