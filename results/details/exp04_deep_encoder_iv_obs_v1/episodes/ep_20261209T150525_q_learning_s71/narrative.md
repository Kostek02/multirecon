# Episode narrative: ep_20261209T150525_q_learning_s71

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 71
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=115.2358 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 4 | service_scan(sink) | 12 | 0.00 | Q margin=111.8594 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=98.5225 | — |
| 6 | subnet_discovery(corp) | 3 | 0.00 | Q margin=67.742 | — |
| 7 | service_scan(corp) | 7 | 0.00 | Q margin=32.8024 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=29.261 | — |
| 9 | host_discovery(ops) | 3 | 0.00 | Q margin=22.4279 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=19.9407 | — |
| 11 | host_discovery(dc) | 1 | 1.00 | Q margin=4.3043 | — |
| 12 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T150525_q_learning_s71  strategy=q_learning  seed=71  backend=stochastic_fixture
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
      q_learning: Q=118.5358 margin=115.2358
      scan_duration_ms=0
   3  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      18
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=183.92 margin=90.0449
   4  service_scan(sink)        +6h,+6s   0.55   0.55   0.00     87.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=12
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.55   0.55   0.00     33.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=117.4838 margin=98.5225
   6  subnet_discovery(corp)       +3h   0.70   0.55   0.00     28.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   7  service_scan(corp)        +2h,+5s   0.80   0.80   0.00     42.0       8
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=7
      q_learning: Q=41.961 margin=32.8024
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.80   0.80   0.00     33.0       6
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=30.7628 margin=29.261
   9  host_discovery(ops)          +3h   0.95   0.80   0.00     29.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=22.7795 margin=22.4279
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.95   0.80   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=19.9407 margin=19.9407
  11  host_discovery(dc)           +1h   1.00   0.80   1.00      9.0       2 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=4.3043 margin=4.3043
      scan_duration_ms=0
  12  stop                           —   1.00   0.80   1.00      0.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 12 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 11
```
