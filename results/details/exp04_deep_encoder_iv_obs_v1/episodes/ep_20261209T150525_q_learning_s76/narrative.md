# Episode narrative: ep_20261209T150525_q_learning_s76

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 76
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=127.5429 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 4 | service_scan(sink) | 10 | 0.00 | Q margin=111.8594 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=102.9919 | — |
| 6 | service_scan(sink) | 2 | 0.00 | Q margin=84.4991 | — |
| 7 | subnet_discovery(corp) | 4 | 0.00 | Q margin=67.742 | — |
| 8 | host_discovery(corp) | 0 | 0.00 | Q margin=28.9324 | redundant |
| 9 | host_discovery(corp) | 0 | 0.00 | Q margin=28.9324 | redundant |
| 10 | host_discovery(corp) | 1 | 0.00 | Q margin=28.9324 | — |
| 11 | pivot(bridge01) | 1 | 0.00 | Q margin=67.8364 | — |
| 12 | host_discovery(ops) | 3 | 0.00 | Q margin=43.8861 | — |
| 13 | pivot(relay01) | 1 | 0.00 | Q margin=37.5789 | — |

## ASCII summary

```
Episode: ep_20261209T150525_q_learning_s76  strategy=q_learning  seed=76  backend=stochastic_fixture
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
   4  service_scan(sink)        +5h,+5s   0.50   0.50   0.00     72.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=10
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      13
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=115.4709 margin=102.9919
   6  service_scan(sink)        +1h,+1s   0.55   0.55   0.00     12.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=94.4816 margin=84.4991
      scan_duration_ms=0
   7  subnet_discovery(corp)       +4h   0.75   0.55   0.00     38.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   8  host_discovery(corp)           —   0.75   0.55   0.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=34.5675 margin=28.9324
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.75   0.55   0.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=34.5675 margin=28.9324
      scan_duration_ms=0
  10  host_discovery(corp)         +1h   0.80   0.55   0.00      9.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=34.5675 margin=28.9324
      scan_duration_ms=0
  11  pivot(bridge01)            +1net   0.80   0.55   0.00     33.0       3
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=77.6258 margin=67.8364
  12  host_discovery(ops)          +3h   0.95   0.55   0.00     29.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=52.4551 margin=43.8861
      scan_duration_ms=0
  13  pivot(relay01)             +1net   0.95   0.55   0.00     33.0       0
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=37.5789 margin=37.5789

Finished: 13 steps, critical=0.00, service=0.55, reason=budget_exhausted
```
