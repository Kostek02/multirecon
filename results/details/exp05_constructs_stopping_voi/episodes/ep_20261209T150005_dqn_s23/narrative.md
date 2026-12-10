# Episode narrative: ep_20261209T150005_dqn_s23

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=2.8777 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=0.4543 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=10.8626 | — |
| 4 | subnet_discovery(internal) | 2 | 0.00 | Q margin=0.752 | — |
| 5 | host_discovery(internal) | 1 | 1.00 | Q margin=1.6935 | — |
| 6 | stop | 0 | 1.00 | Q margin=0.4915 | — |

## ASCII summary

```
Episode: ep_20261209T150005_dqn_s23  strategy=dqn  seed=23  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.20   0.20   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.60   0.60   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.60   0.60   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(internal)  +1h,+1s   0.80   0.80   0.00     28.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  host_discovery(internal)     +1h   1.00   0.80   1.00      9.0       5 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   6  stop                           —   1.00   0.80   1.00      0.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 6 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 5
```
