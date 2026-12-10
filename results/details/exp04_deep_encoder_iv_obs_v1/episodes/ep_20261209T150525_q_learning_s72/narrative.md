# Episode narrative: ep_20261209T150525_q_learning_s72

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 72
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=127.5429 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=127.5429 | — |
| 4 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 5 | service_scan(sink) | 0 | 0.00 | Q margin=111.8594 | redundant |
| 6 | service_scan(sink) | 10 | 0.00 | Q margin=111.8594 | — |
| 7 | pivot(jump01) | 1 | 0.00 | Q margin=102.9919 | — |
| 8 | service_scan(sink) | 2 | 0.00 | Q margin=84.4991 | — |
| 9 | subnet_discovery(corp) | 4 | 0.00 | Q margin=67.742 | — |
| 10 | pivot(bridge01) | 1 | 0.00 | Q margin=32.4239 | — |

## ASCII summary

```
Episode: ep_20261209T150525_q_learning_s72  strategy=q_learning  seed=72  backend=stochastic_fixture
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
   5  service_scan(sink)             —   0.25   0.25   0.00     -5.0      12
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   6  service_scan(sink)        +5h,+5s   0.50   0.50   0.00     72.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=10
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   7  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=115.4709 margin=102.9919
   8  service_scan(sink)        +1h,+1s   0.55   0.55   0.00     12.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=94.4816 margin=84.4991
      scan_duration_ms=0
   9  subnet_discovery(corp)       +4h   0.75   0.55   0.00     38.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=91.8433 margin=67.742
      scan_duration_ms=0
  10  pivot(bridge01)            +1net   0.75   0.55   0.00     33.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=66.9914 margin=32.4239

Finished: 10 steps, critical=0.00, service=0.55, reason=budget_exhausted
```
