# Episode narrative: ep_20261209T150520_q_learning_s30

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 30
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=83.2845 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 3 | service_scan(sink) | 6 | 0.00 | Q margin=111.8594 | — |
| 4 | stop | 0 | 0.00 | Q margin=0.0899 | — |

## ASCII summary

```
Episode: ep_20261209T150520_q_learning_s30  strategy=q_learning  seed=30  backend=stochastic_fixture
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
   3  service_scan(sink)        +3h,+3s   0.40   0.40   0.00     42.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   4  stop                           —   0.40   0.40   0.00      0.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.0899 margin=0.0899

Finished: 4 steps, critical=0.00, service=0.40, reason=stop
```
