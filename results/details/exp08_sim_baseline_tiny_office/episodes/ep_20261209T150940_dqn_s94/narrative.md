# Episode narrative: ep_20261209T150940_dqn_s94

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Seed:** 94
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 2 | 0.00 | Q margin=0.3625 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=3.3381 | — |
| 3 | service_scan(internal) | 0 | 0.00 | Q margin=0.6808 | redundant |
| 4 | service_scan(internal) | 0 | 0.00 | Q margin=0.6723 | redundant |
| 5 | service_scan(internal) | 0 | 0.00 | Q margin=0.6638 | redundant |
| 6 | service_scan(internal) | 0 | 0.00 | Q margin=0.6438 | redundant |
| 7 | service_scan(internal) | 2 | 1.00 | Q margin=0.6226 | — |
| 8 | service_scan(dmz) | 4 | 1.00 | Q margin=3.2316 | — |
| 9 | stop | 0 | 1.00 | Q margin=2.9925 | — |

## ASCII summary

```
Episode: ep_20261209T150940_dqn_s94  strategy=dqn  seed=94  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +2h   0.50   0.00   0.00     19.0      49
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.00   0.00     33.0      47
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(internal)         —   0.50   0.00   0.00     -5.0      44
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  service_scan(internal)         —   0.50   0.00   0.00     -5.0      41
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  service_scan(internal)         —   0.50   0.00   0.00     12.0      38
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  service_scan(internal)         —   0.50   0.00   0.00     -5.0      35
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(internal)    +1h,+1s   0.75   0.25   1.00     27.0      32 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   8  service_scan(dmz)         +1h,+3s   1.00   1.00   1.00     22.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  stop                           —   1.00   1.00   1.00      0.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 9 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 7
```
