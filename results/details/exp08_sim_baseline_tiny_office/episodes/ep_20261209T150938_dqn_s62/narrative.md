# Episode narrative: ep_20261209T150938_dqn_s62

- **Strategy:** dqn
- **Scenario:** tiny_office
- **Seed:** 62
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.3625 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=0.0576 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=3.537 | — |
| 4 | subnet_discovery(internal) | 0 | 0.00 | Q margin=0.2144 | redundant |
| 5 | subnet_discovery(internal) | 2 | 1.00 | Q margin=0.173 | — |
| 6 | service_scan(dmz) | 1 | 1.00 | Q margin=2.6169 | — |
| 7 | stop | 0 | 1.00 | Q margin=2.4424 | — |

## ASCII summary

```
Episode: ep_20261209T150938_dqn_s62  strategy=dqn  seed=62  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +1h   0.25   0.00   0.00      9.0      49
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.75   0.50   0.00     27.0      46
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.75   0.50   0.00     33.0      44
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(internal)       —   0.75   0.50   0.00     -4.0      42
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  subnet_discovery(internal)  +1h,+1s   1.00   0.75   1.00     13.0      40 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   6  service_scan(dmz)            +1s   1.00   1.00   1.00      2.0      37
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  stop                           —   1.00   1.00   1.00      0.0      37
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 7 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 5
```
