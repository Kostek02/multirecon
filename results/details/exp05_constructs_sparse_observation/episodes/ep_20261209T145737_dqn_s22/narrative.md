# Episode narrative: ep_20261209T145737_dqn_s22

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=1.8859 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=1.8336 | — |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=0.7387 | redundant |
| 4 | service_scan(dmz) | 0 | 0.00 | Q margin=0.3914 | redundant |
| 5 | host_discovery(internal) | 0 | 0.00 | Q margin=0.2605 | redundant |
| 6 | host_discovery(internal) | 1 | 1.00 | Q margin=1.3356 | — |
| 7 | stop | 0 | 1.00 | Q margin=1.5995 | — |

## ASCII summary

```
Episode: ep_20261209T145737_dqn_s22  strategy=dqn  seed=22  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  host_discovery(internal)       —   0.50   0.50   0.00     14.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(internal)     +1h   0.75   0.50   1.00      9.0       3 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   7  stop                           —   0.75   0.50   1.00      0.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 7 steps, critical=1.00, service=0.50, reason=stop
Critical discovered at step 6
```
