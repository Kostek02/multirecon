# Episode narrative: ep_20261209T150010_dqn_s67

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Seed:** 67
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=2.8777 | — |
| 2 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.3436 | redundant |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.3221 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=11.199 | — |
| 5 | service_scan(internal) | 2 | 1.00 | Q margin=0.209 | — |
| 6 | subnet_discovery(internal) | 0 | 1.00 | Q margin=3.1012 | redundant |
| 7 | subnet_discovery(internal) | 2 | 1.00 | Q margin=3.8093 | — |
| 8 | stop | 0 | 1.00 | Q margin=2.0581 | — |

## ASCII summary

```
Episode: ep_20261209T150010_dqn_s67  strategy=dqn  seed=67  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  host_discovery(dmz)            —   0.40   0.40   0.00     -3.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.60   0.40   0.00      9.0      11
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.60   0.40   0.00     33.0       9
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(internal)    +1h,+1s   0.80   0.60   1.00     12.0       6 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   6  subnet_discovery(internal)       —   0.80   0.60   1.00     13.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  subnet_discovery(internal)  +1h,+1s   1.00   0.80   1.00     13.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   8  stop                           —   1.00   0.80   1.00      0.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=3

Finished: 8 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 5
```
