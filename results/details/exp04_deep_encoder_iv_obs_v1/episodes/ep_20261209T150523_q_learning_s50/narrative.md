# Episode narrative: ep_20261209T150523_q_learning_s50

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 50
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=127.5429 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=127.5429 | — |
| 4 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 5 | service_scan(sink) | 12 | 0.00 | Q margin=111.8594 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=98.5225 | — |
| 7 | subnet_discovery(corp) | 4 | 0.00 | Q margin=67.742 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=32.4239 | — |
| 9 | host_discovery(corp) | 1 | 0.00 | Q margin=41.8162 | — |
| 10 | host_discovery(ops) | 2 | 0.00 | Q margin=43.8861 | — |
| 11 | service_scan(ops) | 4 | 0.00 | Q margin=23.1869 | — |
| 12 | stop | 0 | 0.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T150523_q_learning_s50  strategy=q_learning  seed=50  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.20   0.20   0.00     -5.0      20
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=182.4395 margin=127.5429
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      17
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=182.4395 margin=127.5429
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
   7  subnet_discovery(corp)       +4h   0.75   0.55   0.00     38.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.75   0.55   0.00     33.0       6
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=66.9914 margin=32.4239
   9  host_discovery(corp)         +1h   0.80   0.55   0.00      9.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=49.4973 margin=41.8162
      scan_duration_ms=0
  10  host_discovery(ops)          +2h   0.90   0.55   0.00     19.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=52.4551 margin=43.8861
      scan_duration_ms=0
  11  service_scan(ops)         +1h,+3s   0.95   0.70   0.00     22.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=26.282 margin=23.1869
      scan_duration_ms=0
  12  stop                           —   0.95   0.70   0.00      0.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.0 margin=0.3

Finished: 12 steps, critical=0.00, service=0.70, reason=stop
```
