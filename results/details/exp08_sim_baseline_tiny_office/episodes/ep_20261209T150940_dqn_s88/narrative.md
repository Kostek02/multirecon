# Episode narrative: ep_20261209T150940_dqn_s88

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Seed:** 88
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.3625 | — |
| 2 | service_scan(dmz) | 3 | 0.00 | Q margin=0.0576 | — |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.9796 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=3.3937 | — |
| 5 | host_discovery(internal) | 2 | 1.00 | Q margin=0.0521 | — |
| 6 | service_scan(dmz) | 0 | 1.00 | Q margin=2.2048 | redundant |
| 7 | service_scan(dmz) | 1 | 1.00 | Q margin=2.1543 | — |
| 8 | stop | 0 | 1.00 | Q margin=2.7366 | — |

## ASCII summary

```
Episode: ep_20261209T150940_dqn_s88  strategy=dqn  seed=88  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +1h   0.25   0.00   0.00      9.0      49
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+2s   0.50   0.50   0.00     17.0      46
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.75   0.50   0.00      9.0      45
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.75   0.50   0.00     33.0      43
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(internal)  +1h,+1s   1.00   0.75   1.00     14.0      42 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   6  service_scan(dmz)              —   1.00   0.75   1.00     -5.0      39
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(dmz)            +1s   1.00   1.00   1.00      2.0      36
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  stop                           —   1.00   1.00   1.00      0.0      36
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=3

Finished: 8 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 5
```
