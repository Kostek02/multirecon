# Episode narrative: ep_20261209T145723_heuristic_s62

- **Strategy:** heuristic
- **Scenario:** sparse_observation_v1
- **Seed:** 62
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 2 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.0 |
| 3 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.6667 |
| 4 | host_discovery(internal) | 1 | 1.00 | R4 | cat=0.6667 |
| 5 | service_scan(internal) | 1 | 1.00 | R3 | cat=0.6667 |
| 6 | stop | 0 | 1.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T145723_heuristic_s62  strategy=heuristic  seed=62  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +2h   0.50   0.00   0.00     19.0      15
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+3s   0.75   0.75   0.00     22.0      12
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.75   0.75   0.00     33.0      10
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   4  host_discovery(internal)     +1h   1.00   0.75   1.00      9.0       9 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(internal)       +1s   1.00   1.00   1.00      2.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   6  stop                           —   1.00   1.00   1.00      0.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=1.00 steps_after_critical=2

Finished: 6 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 4
```
