# Episode narrative: ep_20261209T150005_dqn_s25

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Seed:** 25
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=2.8777 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=2.2723 | — |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.3927 | — |
| 4 | host_discovery(internal) | 1 | 1.00 | Q margin=1.2917 | — |
| 5 | subnet_discovery(internal) | 2 | 1.00 | Q margin=2.0227 | — |
| 6 | host_discovery(internal) | 0 | 1.00 | Q margin=0.5409 | redundant |
| 7 | host_discovery(internal) | 0 | 1.00 | Q margin=0.5887 | redundant |
| 8 | host_discovery(internal) | 0 | 1.00 | Q margin=0.5587 | redundant |
| 9 | host_discovery(internal) | 0 | 1.00 | Q margin=0.4289 | redundant |
| 10 | host_discovery(internal) | 0 | 1.00 | Q margin=0.2856 | redundant |
| 11 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0376 | redundant |
| 12 | stop | 0 | 1.00 | Q margin=0.1515 | — |

## ASCII summary

```
Episode: ep_20261209T150005_dqn_s25  strategy=dqn  seed=25  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(dmz)          +1h   0.60   0.40   0.00      9.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   4  host_discovery(internal)     +1h   0.80   0.40   1.00      9.0       9 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   5  subnet_discovery(internal)  +1h,+1s   1.00   0.60   1.00     13.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  host_discovery(internal)       —   1.00   0.60   1.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(internal)       —   1.00   0.60   1.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  host_discovery(internal)       —   1.00   0.60   1.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(internal)       —   1.00   0.60   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(internal)       —   1.00   0.60   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(internal)       —   1.00   0.60   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  stop                           —   1.00   0.60   1.00      0.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=8

Finished: 12 steps, critical=1.00, service=0.60, reason=stop
Critical discovered at step 4
```
