# Episode narrative: ep_20261209T151107_heuristic_s36

- **Strategy:** heuristic
- **Scenario:** small_office
- **Seed:** 36
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 1 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.0 |
| 3 | service_scan(dmz) | 7 | 0.00 | R3 | cat=0.0 |
| 4 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.75 |
| 5 | host_discovery(user_lan) | 2 | 0.00 | R4 | cat=0.75 |
| 6 | pivot(files01) | 1 | 0.00 | R2 | cat=0.75 |
| 7 | service_scan(user_lan) | 2 | 0.00 | R3 | cat=0.75 |
| 8 | host_discovery(server_lan) | 0 | 0.00 | R4 | redundant, cat=0.75 |
| 9 | host_discovery(server_lan) | 1 | 1.00 | R4 | cat=0.75 |
| 10 | service_scan(server_lan) | 1 | 1.00 | R3 | cat=0.75 |
| 11 | stop | 0 | 1.00 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151107_heuristic_s36  strategy=heuristic  seed=36  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +1h   0.12   0.00   0.00      9.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.12   0.00   0.00     -5.0      36
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   3  service_scan(dmz)         +3h,+4s   0.50   0.50   0.00     47.0      33
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      31
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   5  host_discovery(user_lan)     +2h   0.75   0.50   0.00     19.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   6  pivot(files01)             +1net   0.75   0.50   0.00     33.0      28
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   7  service_scan(user_lan)       +2s   0.75   0.75   0.00      7.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(server_lan)       —   0.75   0.75   0.00     -3.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   9  host_discovery(server_lan)     +1h   0.88   0.75   1.00      9.0      23 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  10  service_scan(server_lan)     +1s   0.88   0.88   1.00      2.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  11  stop                           —   0.88   0.88   1.00      0.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=1.00 steps_after_critical=2

Finished: 11 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 9
```
