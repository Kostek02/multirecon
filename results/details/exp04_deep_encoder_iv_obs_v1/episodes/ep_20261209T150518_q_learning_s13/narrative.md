# Episode narrative: ep_20261209T150518_q_learning_s13

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 13
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=98.5225 | — |
| 5 | subnet_discovery(corp) | 4 | 0.00 | Q margin=67.742 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=32.4239 | — |
| 7 | host_discovery(corp) | 1 | 0.00 | Q margin=41.8162 | — |
| 8 | host_discovery(ops) | 3 | 0.00 | Q margin=43.8861 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=35.2989 | — |
| 10 | service_scan(dc) | 2 | 1.00 | Q margin=8.7391 | — |
| 11 | service_scan(corp) | 4 | 1.00 | Q margin=10.6142 | — |
| 12 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |

## ASCII summary

```
Episode: ep_20261209T150518_q_learning_s13  strategy=q_learning  seed=13  backend=stochastic_fixture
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
   3  service_scan(sink)        +6h,+6s   0.55   0.55   0.00     87.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=12
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.55   0.55   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=117.4838 margin=98.5225
   5  subnet_discovery(corp)       +4h   0.75   0.55   0.00     38.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.75   0.55   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=66.9914 margin=32.4239
   7  host_discovery(corp)         +1h   0.80   0.55   0.00      9.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=49.4973 margin=41.8162
      scan_duration_ms=0
   8  host_discovery(ops)          +3h   0.95   0.55   0.00     29.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=52.4551 margin=43.8861
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.95   0.55   0.00     33.0       8
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=37.5789 margin=35.2989
  10  service_scan(dc)          +1h,+1s   1.00   0.60   1.00     12.0       5 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=10.5183 margin=8.7391
      scan_duration_ms=0
  11  service_scan(corp)           +4s   1.00   0.80   1.00     17.0       2
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=10.6142 margin=10.6142
      scan_duration_ms=0
  12  host_discovery(dmz)            —   1.00   0.80   1.00     -3.0       1
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   1.00   0.80   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 13 steps, critical=1.00, service=0.80, reason=budget_exhausted
Critical discovered at step 10
```
