# Episode narrative: ep_20261209T150721_q_learning_s31

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 31
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=86.1424 | redundant |
| 2 | host_discovery(dmz) | 5 | 0.00 | Q margin=8.949 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=1.8683 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=3.3 | — |
| 5 | subnet_discovery(sink) | 6 | 0.00 | Q margin=4.8 | — |
| 6 | host_discovery(corp) | 4 | 0.00 | Q margin=0.0 | unseen_state |
| 7 | host_discovery(corp) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 8 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150721_q_learning_s31  strategy=q_learning  seed=31  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=135.7421 margin=86.1424
      scan_duration_ms=0
   2  host_discovery(dmz)          +5h   0.25   0.00   0.00     49.0      22
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=8.949 margin=8.949
      scan_duration_ms=0
   3  pivot(apex01)              +1net   0.25   0.00   0.00     33.0      20
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=1.8683
   4  pivot(jump01)              +1net   0.25   0.00   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=3.3
   5  subnet_discovery(sink)       +6h   0.55   0.00   0.00     58.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=4.8 margin=4.8
      scan_duration_ms=0
   6  host_discovery(corp)         +4h   0.75   0.00   0.00     39.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  host_discovery(corp)         +1h   0.80   0.00   0.00      9.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(corp)           —   0.80   0.00   0.00     -3.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.80   0.00   0.00     -3.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)           —   0.80   0.00   0.00     -3.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(corp)           —   0.80   0.00   0.00     -3.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       7
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       6
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       3
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       1
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.80   0.00   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 21 steps, critical=0.00, service=0.00, reason=budget_exhausted
```
