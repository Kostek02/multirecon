# Episode narrative: ep_20261209T150013_dqn_s99

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Seed:** 99
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=2.8777 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=8.5989 | — |
| 3 | subnet_discovery(internal) | 2 | 0.00 | Q margin=0.3175 | — |
| 4 | host_discovery(internal) | 0 | 0.00 | Q margin=2.1492 | redundant |
| 5 | host_discovery(internal) | 1 | 1.00 | Q margin=2.0488 | — |
| 6 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0114 | redundant |
| 7 | stop | 0 | 1.00 | Q margin=0.2031 | — |

## ASCII summary

```
Episode: ep_20261209T150013_dqn_s99  strategy=dqn  seed=99  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.60   0.60   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.60   0.60   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  subnet_discovery(internal)  +1h,+1s   0.80   0.80   0.00     13.0       9
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  host_discovery(internal)       —   0.80   0.80   0.00     -3.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  host_discovery(internal)     +1h   1.00   0.80   1.00      9.0       7 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   6  host_discovery(internal)       —   1.00   0.80   1.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  stop                           —   1.00   0.80   1.00      0.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 7 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 5
```
