# Episode narrative: ep_20261209T150519_q_learning_s17

- **Strategy:** q_learning
- **Scenario:** deep_chain_v1
- **Seed:** 17
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=83.2845 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=127.5429 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=90.0449 | — |
| 4 | service_scan(sink) | 6 | 0.00 | Q margin=111.8594 | — |
| 5 | stop | 0 | 0.00 | Q margin=0.0899 | — |

## ASCII summary

```
Episode: ep_20261209T150519_q_learning_s17  strategy=q_learning  seed=17  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      q_learning: Q=230.9285 margin=83.2845
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      20
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=182.4395 margin=127.5429
      scan_duration_ms=0
   3  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      18
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=183.92 margin=90.0449
   4  service_scan(sink)        +3h,+3s   0.40   0.40   0.00     42.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=163.5557 margin=111.8594
      scan_duration_ms=0
   5  stop                           —   0.40   0.40   0.00      0.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.0899 margin=0.0899

Finished: 5 steps, critical=0.00, service=0.40, reason=stop
```
