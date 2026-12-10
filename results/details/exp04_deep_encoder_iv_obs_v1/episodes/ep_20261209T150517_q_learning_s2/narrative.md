# Episode narrative: ep_20261209T150517_q_learning_s2

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 2
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=127.5429 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 4 | service_scan(sink) | 8 | 0.00 | Q margin=111.8594 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=60.0373 | — |
| 6 | host_discovery(corp) | 4 | 0.00 | Q margin=36.2363 | — |
| 7 | host_discovery(corp) | 0 | 0.00 | Q margin=12.7848 | redundant |
| 8 | host_discovery(corp) | 1 | 0.00 | Q margin=12.7848 | — |
| 9 | service_scan(corp) | 5 | 0.00 | Q margin=24.5514 | — |
| 10 | subnet_discovery(sink) | 2 | 0.00 | Q margin=21.2809 | — |
| 11 | pivot(bridge01) | 1 | 0.00 | Q margin=37.5996 | — |
| 12 | host_discovery(ops) | 3 | 0.00 | Q margin=37.2915 | — |
| 13 | pivot(relay01) | 1 | 0.00 | Q margin=32.7295 | — |

## ASCII summary

```
Episode: ep_20261209T150517_q_learning_s2  strategy=q_learning  seed=2  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      20
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=182.4395 margin=127.5429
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
   7  host_discovery(corp)           —   0.65   0.45   0.00     -3.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=14.8983 margin=12.7848
      scan_duration_ms=0
   8  host_discovery(corp)         +1h   0.70   0.45   0.00      9.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=14.8983 margin=12.7848
      scan_duration_ms=0
   9  service_scan(corp)           +5s   0.70   0.70   0.00     22.0       7
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=27.8514 margin=24.5514
      scan_duration_ms=0
  10  subnet_discovery(sink)       +2h   0.80   0.70   0.00     18.0       5
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=22.5635 margin=21.2809
      scan_duration_ms=0
  11  pivot(bridge01)            +1net   0.80   0.70   0.00     33.0       3
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=39.3873 margin=37.5996
  12  host_discovery(ops)          +3h   0.95   0.70   0.00     29.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=37.2915 margin=37.2915
      scan_duration_ms=0
  13  pivot(relay01)             +1net   0.95   0.70   0.00     33.0       0
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=32.7295 margin=32.7295

Finished: 13 steps, critical=0.00, service=0.70, reason=budget_exhausted
```
