# Episode narrative: ep_20261209T145733_q_learning_s80

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 80
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=25.8246 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=19.5426 | redundant |
| 3 | host_discovery(dmz) | 2 | 0.00 | Q margin=1.5211 | — |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=0.0 | — |
| 6 | stop | 0 | 0.00 | Q margin=0.076 | — |

## ASCII summary

```
Episode: ep_20261209T145733_q_learning_s80  strategy=q_learning  seed=80  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.25   0.25   0.00     -5.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=23.3681 margin=19.5426
      scan_duration_ms=0
   3  host_discovery(dmz)          +2h   0.75   0.25   0.00     19.0       9
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=1.5211 margin=1.5211
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.75   0.25   0.00     -3.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.75   0.25   0.00     33.0       6
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.0 margin=0.0
   6  stop                           —   0.75   0.25   0.00      0.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.076 margin=0.076

Finished: 6 steps, critical=0.00, service=0.25, reason=stop
```
