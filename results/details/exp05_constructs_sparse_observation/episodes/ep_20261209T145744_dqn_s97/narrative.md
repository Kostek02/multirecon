# Episode narrative: ep_20261209T145744_dqn_s97

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Seed:** 97
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=1.8859 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=0.5433 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=0.4252 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=3.9775 | — |
| 5 | host_discovery(internal) | 1 | 1.00 | Q margin=0.2605 | — |
| 6 | stop | 0 | 1.00 | Q margin=1.765 | — |

## ASCII summary

```
Episode: ep_20261209T145744_dqn_s97  strategy=dqn  seed=97  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.25   0.25   0.00     -5.0      10
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0       7
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       5
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(internal)     +1h   0.75   0.50   1.00      9.0       4 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   6  stop                           —   0.75   0.50   1.00      0.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 6 steps, critical=1.00, service=0.50, reason=stop
Critical discovered at step 5
```
