# Episode narrative: ep_20261209T151111_heuristic_s79

- **Strategy:** heuristic
- **Scenario:** small_office
- **Seed:** 79
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 3 | 0.00 | R3 | cat=0.0 |
| 4 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.5 |
| 5 | host_discovery(user_lan) | 2 | 0.00 | R4 | cat=0.75 |
| 6 | pivot(files01) | 1 | 0.00 | R2 | cat=0.75 |
| 7 | service_scan(user_lan) | 4 | 0.00 | R3 | cat=0.75 |
| 8 | host_discovery(server_lan) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 9 | host_discovery(server_lan) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 10 | host_discovery(server_lan) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 11 | host_discovery(server_lan) | 1 | 1.00 | R4 | cat=0.75 |
| 12 | service_scan(server_lan) | 1 | 1.00 | R3 | cat=0.75 |
| 13 | stop | 0 | 1.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151111_heuristic_s79  strategy=heuristic  seed=79  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +4h   0.50   0.00   0.00     39.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.00   0.00     33.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  service_scan(dmz)            +3s   0.50   0.38   0.00     12.0      34
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   4  service_scan(dmz)            +1s   0.50   0.50   0.00      2.0      31
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   5  host_discovery(user_lan)     +2h   0.75   0.50   0.00     19.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   6  pivot(files01)             +1net   0.75   0.50   0.00     33.0      28
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   7  service_scan(user_lan)    +1h,+3s   0.88   0.88   0.00     22.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(server_lan)       —   0.88   0.88   0.00     -3.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   9  host_discovery(server_lan)       —   0.88   0.88   0.00     -3.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
  10  host_discovery(server_lan)       —   0.88   0.88   0.00     -3.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
  11  host_discovery(server_lan)     +1h   1.00   0.88   1.00      9.0      21 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  12  service_scan(server_lan)     +1s   1.00   1.00   1.00      2.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  13  stop                           —   1.00   1.00   1.00      0.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=1.00 steps_after_critical=2

Finished: 13 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 11
```
