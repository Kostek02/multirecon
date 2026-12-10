# Episode narrative: ep_20261209T150521_q_learning_s38

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 38
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 10 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=102.9919 | — |
| 5 | service_scan(sink) | 2 | 0.00 | Q margin=84.4991 | — |
| 6 | subnet_discovery(corp) | 4 | 0.00 | Q margin=67.742 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=32.4239 | — |
| 8 | host_discovery(corp) | 1 | 0.00 | Q margin=41.8162 | — |
| 9 | host_discovery(ops) | 3 | 0.00 | Q margin=43.8861 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=35.2989 | — |
| 11 | service_scan(dc) | 2 | 1.00 | Q margin=8.7391 | — |
| 12 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T150521_q_learning_s38  strategy=q_learning  seed=38  backend=stochastic_fixture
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
   6  subnet_discovery(corp)       +4h   0.75   0.55   0.00     38.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.75   0.55   0.00     33.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=66.9914 margin=32.4239
   8  host_discovery(corp)         +1h   0.80   0.55   0.00      9.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=49.4973 margin=41.8162
      scan_duration_ms=0
   9  host_discovery(ops)          +3h   0.95   0.55   0.00     29.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=52.4551 margin=43.8861
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.95   0.55   0.00     33.0       5
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=37.5789 margin=35.2989
  11  service_scan(dc)          +1h,+1s   1.00   0.60   1.00     12.0       2 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=10.5183 margin=8.7391
      scan_duration_ms=0
  12  stop                           —   1.00   0.60   1.00      0.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.0

Finished: 12 steps, critical=1.00, service=0.60, reason=stop
Critical discovered at step 11
```
