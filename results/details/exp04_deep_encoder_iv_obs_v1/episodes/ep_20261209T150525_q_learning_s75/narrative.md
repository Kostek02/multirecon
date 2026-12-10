# Episode narrative: ep_20261209T150525_q_learning_s75

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 75
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 8 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=60.0373 | — |
| 5 | host_discovery(corp) | 4 | 0.00 | Q margin=36.2363 | — |
| 6 | host_discovery(corp) | 1 | 0.00 | Q margin=12.7848 | — |
| 7 | service_scan(corp) | 5 | 0.00 | Q margin=24.5514 | — |
| 8 | subnet_discovery(sink) | 2 | 0.00 | Q margin=21.2809 | — |
| 9 | pivot(bridge01) | 1 | 0.00 | Q margin=37.5996 | — |
| 10 | host_discovery(ops) | 3 | 0.00 | Q margin=37.2915 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=32.7295 | — |
| 12 | host_discovery(dc) | 0 | 0.00 | Q margin=6.7078 | redundant |
| 13 | host_discovery(dc) | 1 | 1.00 | Q margin=6.7078 | — |
| 14 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T150525_q_learning_s75  strategy=q_learning  seed=75  backend=stochastic_fixture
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
   5  host_discovery(corp)         +4h   0.65   0.45   0.00     39.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=43.8447 margin=36.2363
      scan_duration_ms=0
   6  host_discovery(corp)         +1h   0.70   0.45   0.00      9.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=14.8983 margin=12.7848
      scan_duration_ms=0
   7  service_scan(corp)           +5s   0.70   0.70   0.00     22.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=27.8514 margin=24.5514
      scan_duration_ms=0
   8  subnet_discovery(sink)       +2h   0.80   0.70   0.00     18.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=22.5635 margin=21.2809
      scan_duration_ms=0
   9  pivot(bridge01)            +1net   0.80   0.70   0.00     33.0       7
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=39.3873 margin=37.5996
  10  host_discovery(ops)          +3h   0.95   0.70   0.00     29.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=37.2915 margin=37.2915
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.95   0.70   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=32.7295 margin=32.7295
  12  host_discovery(dc)             —   0.95   0.70   0.00     -3.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=6.7078 margin=6.7078
      scan_duration_ms=0
  13  host_discovery(dc)           +1h   1.00   0.70   1.00      9.0       2 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=6.7078 margin=6.7078
      scan_duration_ms=0
  14  stop                           —   1.00   0.70   1.00      0.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 14 steps, critical=1.00, service=0.70, reason=stop
Critical discovered at step 13
```
