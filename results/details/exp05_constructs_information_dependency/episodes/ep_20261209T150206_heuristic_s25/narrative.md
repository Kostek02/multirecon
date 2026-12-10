# Episode narrative: ep_20261209T150206_heuristic_s25

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Seed:** 25
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 2 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.0 |
| 3 | host_discovery(dmz) | 1 | 0.00 | R7 | cat=0.5 |
| 4 | service_scan(dmz) | 2 | 0.00 | R3 | cat=0.5 |
| 5 | host_discovery(corp) | 4 | 0.00 | R4 | cat=0.5 |
| 6 | service_scan(corp) | 5 | 0.00 | R3 | cat=0.5 |
| 7 | host_discovery(ops) | 4 | 0.00 | R4 | cat=0.75 |
| 8 | service_scan(ops) | 4 | 0.00 | R3 | cat=0.75 |
| 9 | pivot(bastion01) | 1 | 0.00 | R2 | cat=0.75 |
| 10 | host_discovery(secure) | 4 | 1.00 | R4 | cat=0.75 |
| 11 | service_scan(secure) | 4 | 1.00 | R3 | cat=0.75 |
| 12 | stop | 0 | 1.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T150206_heuristic_s25  strategy=heuristic  seed=25  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +2h   0.12   0.00   0.00     19.0      29
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+3s   0.19   0.19   0.00     22.0      26
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.25   0.19   0.00      9.0      25
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R7
      scan_duration_ms=0
   4  service_scan(dmz)         +1s,+1net   0.25   0.25   0.00     17.0      22
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
   5  host_discovery(corp)         +4h   0.50   0.25   0.00     39.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   6  service_scan(corp)        +4s,+1net   0.50   0.50   0.00     32.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   7  host_discovery(ops)          +4h   0.75   0.50   0.00     39.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   8  service_scan(ops)            +4s   0.75   0.75   0.00     17.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   9  pivot(bastion01)           +1net   0.75   0.75   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  10  host_discovery(secure)       +4h   1.00   0.75   1.00     39.0      11 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
  11  service_scan(secure)         +4s   1.00   1.00   1.00     17.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
  12  stop                           —   1.00   1.00   1.00      0.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=1.00 steps_after_critical=2

Finished: 12 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 10
```
