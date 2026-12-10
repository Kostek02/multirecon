# Episode narrative: ep_20261209T145732_q_learning_s68

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=25.8246 | redundant |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=19.336 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=18.0566 | — |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=5.1063 | redundant |
| 5 | stop | 0 | 0.00 | Q margin=0.294 | — |

## ASCII summary

```
Episode: ep_20261209T145732_q_learning_s68  strategy=q_learning  seed=68  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=23.6525 margin=19.336
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=19.0801 margin=18.0566
   4  host_discovery(dmz)            —   0.50   0.50   0.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=5.9063 margin=5.1063
      scan_duration_ms=0
   5  stop                           —   0.50   0.50   0.00      0.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.294 margin=0.294

Finished: 5 steps, critical=0.00, service=0.50, reason=stop
```
