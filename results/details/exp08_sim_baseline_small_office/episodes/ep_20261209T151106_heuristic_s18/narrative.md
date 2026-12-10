# Episode narrative: ep_20261209T151106_heuristic_s18

- **Strategy:** heuristic
- **Scenario:** small_office
- **Seed:** 18
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(user_lan) | 1 | 0.00 | R4 | cat=0.75 |
| 5 | service_scan(user_lan) | 3 | 0.00 | R3 | cat=0.75 |
| 6 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 7 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 8 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 9 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 10 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 11 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 12 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 13 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 14 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 15 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 16 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 17 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 18 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 19 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 20 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 21 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 22 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 23 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 24 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 25 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 26 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 27 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 28 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 29 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 30 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 31 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 32 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 33 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 34 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |
| 35 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.75 |

## ASCII summary

```
Episode: ep_20261209T151106_heuristic_s18  strategy=heuristic  seed=18  backend=stochastic_fixture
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
   3  service_scan(dmz)            +4s   0.50   0.50   0.00     17.0      34
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(user_lan)     +1h   0.62   0.50   0.00      9.0      33
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(user_lan)    +1h,+2s   0.75   0.75   0.00     17.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      28
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      27
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      26
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      25
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      23
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      22
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  15  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  16  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  17  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  18  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  19  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  20  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  21  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      14
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  22  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      13
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  23  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      12
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  24  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      11
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  25  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  26  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       9
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  27  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  28  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  29  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  30  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  31  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  32  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  33  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  34  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  35  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0

Finished: 35 steps, critical=0.00, service=0.75, reason=budget_exhausted
```
