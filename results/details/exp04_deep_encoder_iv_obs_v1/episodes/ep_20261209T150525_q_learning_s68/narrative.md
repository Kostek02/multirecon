# Episode narrative: ep_20261209T150525_q_learning_s68

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=115.2358 | redundant |
| 3 | service_scan(dmz) | 4 | 0.00 | Q margin=115.2358 | — |
| 4 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 5 | service_scan(sink) | 12 | 0.00 | Q margin=111.8594 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=98.5225 | — |
| 7 | subnet_discovery(corp) | 5 | 0.00 | Q margin=67.742 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=67.8364 | — |
| 9 | host_discovery(ops) | 3 | 0.00 | Q margin=43.8861 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=35.2989 | — |
| 11 | service_scan(dc) | 2 | 1.00 | Q margin=8.7391 | — |

## ASCII summary

```
Episode: ep_20261209T150525_q_learning_s68  strategy=q_learning  seed=68  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.15   0.15   0.00     -5.0      20
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=118.5358 margin=115.2358
      scan_duration_ms=0
   3  service_scan(dmz)         +2h,+2s   0.25   0.25   0.00     27.0      17
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=118.5358 margin=115.2358
      scan_duration_ms=0
   4  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      15
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=183.92 margin=90.0449
   5  service_scan(sink)        +6h,+6s   0.55   0.55   0.00     87.0      12
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=12
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.55   0.55   0.00     33.0      10
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=117.4838 margin=98.5225
   7  subnet_discovery(corp)       +5h   0.80   0.55   0.00     48.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.80   0.55   0.00     33.0       6
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=77.6258 margin=67.8364
   9  host_discovery(ops)          +3h   0.95   0.55   0.00     29.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=52.4551 margin=43.8861
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.95   0.55   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=37.5789 margin=35.2989
  11  service_scan(dc)          +1h,+1s   1.00   0.60   1.00     12.0       0 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=10.5183 margin=8.7391
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.60, reason=budget_exhausted
Critical discovered at step 11
```
