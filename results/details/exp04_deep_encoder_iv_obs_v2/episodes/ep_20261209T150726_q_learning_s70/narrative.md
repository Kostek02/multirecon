# Episode narrative: ep_20261209T150726_q_learning_s70

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 70
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=86.1424 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=53.7951 | — |
| 3 | subnet_discovery(sink) | 6 | 0.00 | Q margin=28.6543 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.4856 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=3.3 | — |
| 6 | host_discovery(corp) | 4 | 0.00 | Q margin=3.9 | — |
| 7 | host_discovery(corp) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 8 | host_discovery(sink) | 0 | 0.00 | Q margin=0.0 | redundant |
| 9 | pivot(bridge01) | 1 | 0.00 | Q margin=0.0 | — |
| 10 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 12 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 14 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 15 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 16 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 17 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 18 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 19 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 20 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |

## ASCII summary

```
Episode: ep_20261209T150726_q_learning_s70  strategy=q_learning  seed=70  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=135.7421 margin=86.1424
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=55.6292 margin=53.7951
   3  subnet_discovery(sink)       +6h   0.50   0.20   0.00     58.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=40.9843 margin=28.6543
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.55   0.20   0.00      9.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=2.4856 margin=2.4856
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.55   0.20   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.3 margin=3.3
   6  host_discovery(corp)         +4h   0.75   0.20   0.00     39.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=3.9 margin=3.9
      scan_duration_ms=0
   7  host_discovery(corp)         +1h   0.80   0.20   0.00      9.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(sink)           —   0.80   0.20   0.00     -3.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  pivot(bridge01)            +1net   0.80   0.20   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
  10  host_discovery(corp)           —   0.80   0.20   0.00     -3.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(dmz)            —   0.80   0.20   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 20 steps, critical=0.00, service=0.20, reason=budget_exhausted
```
