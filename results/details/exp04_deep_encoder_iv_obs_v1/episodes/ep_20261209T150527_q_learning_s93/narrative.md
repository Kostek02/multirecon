# Episode narrative: ep_20261209T150527_q_learning_s93

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 93
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=111.8594 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=98.5225 | — |
| 5 | subnet_discovery(corp) | 3 | 0.00 | Q margin=67.742 | — |
| 6 | service_scan(corp) | 5 | 0.00 | Q margin=32.8024 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=12.1472 | — |
| 8 | host_discovery(ops) | 2 | 0.00 | Q margin=6.8622 | — |
| 9 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(corp) | 1 | 0.00 | Q margin=0.0 | unseen_state |
| 11 | host_discovery(ops) | 1 | 0.00 | Q margin=0.2359 | — |
| 12 | pivot(relay01) | 1 | 0.00 | Q margin=6.27 | — |
| 13 | host_discovery(dc) | 0 | 0.00 | Q margin=0.9 | redundant |
| 14 | host_discovery(dc) | 1 | 1.00 | Q margin=0.9 | — |
| 15 | host_discovery(dc) | 0 | 1.00 | Q margin=0.0 | redundant |

## ASCII summary

```
Episode: ep_20261209T150527_q_learning_s93  strategy=q_learning  seed=93  backend=stochastic_fixture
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
   5  subnet_discovery(corp)       +3h   0.70   0.55   0.00     28.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
   6  service_scan(corp)        +1h,+4s   0.75   0.75   0.00     27.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=41.961 margin=32.8024
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.75   0.75   0.00     33.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=12.1472 margin=12.1472
   8  host_discovery(ops)          +2h   0.85   0.75   0.00     19.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=7.7812 margin=6.8622
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.85   0.75   0.00     -3.0       7
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(corp)         +1h   0.90   0.75   0.00      9.0       6
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  host_discovery(ops)          +1h   0.95   0.75   0.00      9.0       5
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.2359 margin=0.2359
      scan_duration_ms=0
  12  pivot(relay01)             +1net   0.95   0.75   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.27 margin=6.27
  13  host_discovery(dc)             —   0.95   0.75   0.00     -3.0       2
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
  14  host_discovery(dc)           +1h   1.00   0.75   1.00      9.0       1 *crit*
      valid_actions=11
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=0.9 margin=0.9
      scan_duration_ms=0
  15  host_discovery(dc)             —   1.00   0.75   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 15 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 14
```
