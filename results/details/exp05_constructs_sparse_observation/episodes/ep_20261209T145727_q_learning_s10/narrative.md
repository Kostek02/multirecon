# Episode narrative: ep_20261209T145727_q_learning_s10

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Seed:** 10
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=25.8246 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=18.4699 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=33.1619 | — |
| 4 | service_scan(internal) | 0 | 0.00 | Q margin=3.8947 | redundant |
| 5 | host_discovery(internal) | 0 | 0.00 | Q margin=4.1733 | redundant |
| 6 | service_scan(internal) | 2 | 1.00 | Q margin=0.0 | — |
| 7 | stop | 0 | 1.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T145727_q_learning_s10  strategy=q_learning  seed=10  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=48.5281 margin=25.8246
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.75   0.75   0.00     12.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=20.1095 margin=18.4699
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=33.5469 margin=33.1619
   4  service_scan(internal)         —   0.75   0.75   0.00     -5.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=4.6947 margin=3.8947
      scan_duration_ms=0
   5  host_discovery(internal)       —   0.75   0.75   0.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=4.1733 margin=4.1733
      scan_duration_ms=0
   6  service_scan(internal)    +1h,+1s   1.00   1.00   1.00     12.0       1 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  stop                           —   1.00   1.00   1.00      0.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.3

Finished: 7 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 6
```
