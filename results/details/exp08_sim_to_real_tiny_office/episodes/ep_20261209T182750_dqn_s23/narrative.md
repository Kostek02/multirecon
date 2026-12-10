# Episode narrative: ep_20261209T182750_dqn_s23

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Seed:** 23
- **Backend:** live

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 3 | 0.00 | Q margin=0.3625 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=2.4255 | — |
| 3 | host_discovery(internal) | 1 | 1.00 | Q margin=0.0371 | — |
| 4 | service_scan(dmz) | 3 | 1.00 | Q margin=2.9355 | — |
| 5 | subnet_discovery(internal) | 0 | 1.00 | Q margin=0.6076 | redundant |
| 6 | subnet_discovery(internal) | 0 | 1.00 | Q margin=0.5861 | redundant |
| 7 | subnet_discovery(internal) | 0 | 1.00 | Q margin=0.5519 | redundant |
| 8 | subnet_discovery(internal) | 0 | 1.00 | Q margin=0.358 | redundant |
| 9 | stop | 0 | 1.00 | Q margin=0.1298 | — |

## ASCII summary

```
Episode: ep_20261209T182750_dqn_s23  strategy=dqn  seed=23  backend=live
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +3h   0.75   0.00   0.00     29.0      49
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=5519
   2  pivot(jump01)              +1net   0.75   0.00   0.00     33.0      47
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(internal)     +1h   1.00   0.00   1.00     39.0      46 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=11040
   4  service_scan(dmz)            +3s   1.00   0.75   1.00     12.0      43
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=12329
   5  subnet_discovery(internal)       —   1.00   0.75   1.00     -4.0      41
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=10920
   6  subnet_discovery(internal)       —   1.00   0.75   1.00     -4.0      39
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=11251
   7  subnet_discovery(internal)       —   1.00   0.75   1.00     -4.0      37
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=11350
   8  subnet_discovery(internal)       —   1.00   0.75   1.00     -4.0      35
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=11130
   9  stop                           —   1.00   0.75   1.00      0.0      35
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=6

Finished: 9 steps, critical=1.00, service=0.75, reason=stop
Critical discovered at step 3
```
