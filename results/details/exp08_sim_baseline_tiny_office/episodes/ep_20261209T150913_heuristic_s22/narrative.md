# Episode narrative: ep_20261209T150913_heuristic_s22

- **Strategy:** heuristic
- **Scenario:** tiny_office
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 2 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(internal) | 0 | 0.00 | R4 | redundant, cat=0.6667 |
| 5 | host_discovery(internal) | 0 | 0.00 | R4 | redundant, cat=0.6667 |
| 6 | host_discovery(internal) | 2 | 1.00 | R4 | cat=0.6667 |
| 7 | stop | 0 | 1.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T150913_heuristic_s22  strategy=heuristic  seed=22  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +2h   0.50   0.00   0.00     19.0      49
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.00   0.00     33.0      47
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)         +1h,+3s   0.75   0.75   0.00     22.0      44
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(internal)       —   0.75   0.75   0.00     -3.0      43
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   5  host_discovery(internal)       —   0.75   0.75   0.00     -3.0      42
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   6  host_discovery(internal)  +1h,+1s   1.00   1.00   1.00     29.0      41 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   7  stop                           —   1.00   1.00   1.00      0.0      41
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=1.00 steps_after_critical=1

Finished: 7 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 6
```
