# Episode narrative: ep_20261209T150519_q_learning_s22

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=127.5429 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=127.5429 | — |
| 4 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 5 | service_scan(sink) | 8 | 0.00 | Q margin=111.8594 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=60.0373 | — |
| 7 | host_discovery(corp) | 3 | 0.00 | Q margin=36.2363 | — |
| 8 | host_discovery(corp) | 2 | 0.00 | Q margin=16.3522 | — |
| 9 | service_scan(corp) | 4 | 0.00 | Q margin=24.5514 | — |
| 10 | host_discovery(sink) | 2 | 0.00 | Q margin=4.1725 | — |
| 11 | pivot(bridge01) | 1 | 0.00 | Q margin=17.0988 | — |
| 12 | host_discovery(ops) | 3 | 0.00 | Q margin=14.4602 | — |
| 13 | stop | 0 | 0.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T150519_q_learning_s22  strategy=q_learning  seed=22  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.20   0.20   0.00     -5.0      20
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=182.4395 margin=127.5429
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      17
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=182.4395 margin=127.5429
      scan_duration_ms=0
   4  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      15
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=183.92 margin=90.0449
   5  service_scan(sink)        +4h,+4s   0.45   0.45   0.00     57.0      12
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.45   0.45   0.00     33.0      10
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=64.6681 margin=60.0373
   7  host_discovery(corp)         +3h   0.60   0.45   0.00     29.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=43.8447 margin=36.2363
      scan_duration_ms=0
   8  host_discovery(corp)         +2h   0.70   0.45   0.00     19.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=16.3522 margin=16.3522
      scan_duration_ms=0
   9  service_scan(corp)           +4s   0.70   0.65   0.00     17.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=27.8514 margin=24.5514
      scan_duration_ms=0
  10  host_discovery(sink)         +2h   0.80   0.65   0.00     19.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=7.4725 margin=4.1725
      scan_duration_ms=0
  11  pivot(bridge01)            +1net   0.80   0.65   0.00     33.0       2
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=17.0988 margin=17.0988
  12  host_discovery(ops)          +3h   0.95   0.65   0.00     29.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=14.4602 margin=14.4602
      scan_duration_ms=0
  13  stop                           —   0.95   0.65   0.00      0.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.0 margin=0.3

Finished: 13 steps, critical=0.00, service=0.65, reason=stop
```
