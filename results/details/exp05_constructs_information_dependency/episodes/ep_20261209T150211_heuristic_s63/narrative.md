# Episode narrative: ep_20261209T150211_heuristic_s63

- **Strategy:** heuristic
- **Scenario:** information_dependency_v2
- **Seed:** 63
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 3 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 6 | 0.00 | R3 | cat=0.0 |
| 3 | host_discovery(corp) | 3 | 0.00 | R4 | cat=0.5 |
| 4 | service_scan(corp) | 2 | 0.00 | R3 | cat=0.5 |
| 5 | service_scan(corp) | 4 | 0.00 | R3 | cat=0.75 |
| 6 | host_discovery(ops) | 2 | 0.00 | R4 | cat=0.75 |
| 7 | service_scan(ops) | 6 | 0.00 | R3 | cat=0.75 |
| 8 | pivot(bastion01) | 1 | 0.00 | R2 | cat=0.75 |
| 9 | host_discovery(secure) | 3 | 0.00 | R4 | cat=0.75 |
| 10 | service_scan(secure) | 3 | 0.00 | R3 | cat=0.75 |
| 11 | stop | 0 | 0.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T150211_heuristic_s63  strategy=heuristic  seed=63  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +3h   0.19   0.00   0.00     29.0      29
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+4s,+1net   0.25   0.25   0.00     42.0      26
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   3  host_discovery(corp)         +3h   0.44   0.25   0.00     29.0      25
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   4  service_scan(corp)           +2s   0.44   0.38   0.00      7.0      22
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
   5  service_scan(corp)        +1h,+2s,+1net   0.50   0.50   0.00     32.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(ops)          +2h   0.62   0.50   0.00     19.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   7  service_scan(ops)         +2h,+4s   0.75   0.75   0.00     37.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   8  pivot(bastion01)           +1net   0.75   0.75   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   9  host_discovery(secure)       +3h   0.94   0.75   0.00     29.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
  10  service_scan(secure)         +3s   0.94   0.94   0.00     12.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
  11  stop                           —   0.94   0.94   0.00      0.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=0.00 steps_after_critical=None

Finished: 11 steps, critical=0.00, service=0.94, reason=stop
```
