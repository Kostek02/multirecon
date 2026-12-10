# Episode narrative: ep_20261209T151113_heuristic_s99

- **Strategy:** heuristic
- **Scenario:** small_office
- **Seed:** 99
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 3 | 0.00 | R3 | cat=0.0 |
| 4 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.5 |
| 5 | host_discovery(user_lan) | 3 | 0.00 | R4 | cat=0.75 |
| 6 | pivot(files01) | 1 | 0.00 | R2 | cat=0.75 |
| 7 | service_scan(user_lan) | 2 | 0.00 | R3 | cat=0.75 |
| 8 | service_scan(user_lan) | 0 | 0.00 | R3 | redundant, cat=0.75 |
| 9 | service_scan(user_lan) | 0 | 0.00 | R3 | redundant, cat=0.75 |
| 10 | service_scan(user_lan) | 1 | 0.00 | R3 | cat=0.75 |
| 11 | host_discovery(server_lan) | 1 | 1.00 | R4 | cat=0.75 |
| 12 | service_scan(server_lan) | 0 | 1.00 | R3 | redundant, cat=0.75 |
| 13 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 14 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 15 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 16 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 17 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 18 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 19 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 20 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 21 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 22 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 23 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |
| 24 | host_discovery(server_lan) | 0 | 1.00 | R6 | redundant, cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T151113_heuristic_s99  strategy=heuristic  seed=99  backend=stochastic_fixture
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
   5  host_discovery(user_lan)     +3h   0.88   0.50   0.00     29.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   6  pivot(files01)             +1net   0.88   0.50   0.00     33.0      28
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   7  service_scan(user_lan)       +2s   0.88   0.75   0.00      7.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
   8  service_scan(user_lan)         —   0.88   0.75   0.00     -5.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   9  service_scan(user_lan)         —   0.88   0.75   0.00     -5.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
  10  service_scan(user_lan)       +1s   0.88   0.88   0.00      2.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  11  host_discovery(server_lan)     +1h   1.00   0.88   1.00      9.0      15 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
  12  service_scan(server_lan)       —   1.00   0.88   1.00     -5.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
  13  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  14  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  15  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  16  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  17  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  18  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  19  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  20  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  21  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  22  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  23  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  24  host_discovery(server_lan)       —   1.00   0.88   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 24 steps, critical=1.00, service=0.88, reason=budget_exhausted
Critical discovered at step 11
```
