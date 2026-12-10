# Episode narrative: ep_20261209T150006_dqn_s27

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Seed:** 27
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=2.8777 | — |
| 2 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.3436 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=10.3893 | — |
| 4 | service_scan(internal) | 0 | 0.00 | Q margin=0.1342 | redundant |
| 5 | service_scan(internal) | 0 | 0.00 | Q margin=0.2574 | redundant |
| 6 | service_scan(internal) | 2 | 1.00 | Q margin=0.222 | — |
| 7 | stop | 0 | 1.00 | Q margin=1.4343 | — |

## ASCII summary

```
Episode: ep_20261209T150006_dqn_s27  strategy=dqn  seed=27  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  host_discovery(dmz)          +1h   0.60   0.40   0.00      9.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.60   0.40   0.00     33.0      10
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(internal)         —   0.60   0.40   0.00     -5.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  service_scan(internal)         —   0.60   0.40   0.00     -5.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  service_scan(internal)    +1h,+1s   0.80   0.60   1.00     12.0       1 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   7  stop                           —   0.80   0.60   1.00      0.0       1
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 7 steps, critical=1.00, service=0.60, reason=stop
Critical discovered at step 6
```
