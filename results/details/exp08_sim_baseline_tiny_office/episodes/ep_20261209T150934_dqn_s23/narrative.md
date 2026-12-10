# Episode narrative: ep_20261209T150934_dqn_s23

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.3625 | redundant |
| 2 | host_discovery(dmz) | 2 | 0.00 | Q margin=0.3694 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=3.4434 | — |
| 4 | service_scan(internal) | 2 | 1.00 | Q margin=0.675 | — |
| 5 | service_scan(dmz) | 4 | 1.00 | Q margin=2.7096 | — |
| 6 | stop | 0 | 1.00 | Q margin=1.8027 | — |

## ASCII summary

```
Episode: ep_20261209T150934_dqn_s23  strategy=dqn  seed=23  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)            —   0.00   0.00   0.00     -3.0      49
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   2  host_discovery(dmz)          +2h   0.50   0.00   0.00     19.0      48
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.50   0.00   0.00     33.0      46
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(internal)    +1h,+1s   0.75   0.25   1.00     12.0      43 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   5  service_scan(dmz)         +1h,+3s   1.00   1.00   1.00     22.0      40
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  stop                           —   1.00   1.00   1.00      0.0      40
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 6 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 4
```
