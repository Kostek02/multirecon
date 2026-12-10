# Episode narrative: ep_20261209T151338_heuristic_s17

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 17
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 5 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 7 | 0.00 | R3 | cat=0.0 |
| 3 | pivot(host02) | 2 | 0.00 | R2 | cat=0.6667 |
| 4 | host_discovery(mgmt) | 3 | 0.00 | R4 | cat=0.6667 |
| 5 | service_scan(mgmt) | 3 | 0.00 | R3 | cat=0.6667 |
| 6 | host_discovery(vpn) | 2 | 0.00 | R4 | cat=0.6667 |
| 7 | service_scan(vpn) | 4 | 0.00 | R3 | cat=0.6667 |
| 8 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 9 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 10 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 11 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 12 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 13 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 14 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 15 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 16 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 17 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 18 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 19 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 20 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 21 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 22 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 23 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 24 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 25 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 26 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 27 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 28 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 29 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 30 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 31 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 32 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 33 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 34 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 35 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 36 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 37 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |
| 38 | host_discovery(dmz) | 0 | 0.00 | R7 | redundant, cat=0.6667 |

## ASCII summary

```
Episode: ep_20261209T151338_heuristic_s17  strategy=heuristic  seed=17  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +5h   0.10   1.00   0.00     49.0      44
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+6s   0.12   1.00   0.00     37.0      41
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      39
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   4  host_discovery(mgmt)         +3h   0.19   1.00   0.00     29.0      38
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(mgmt)           +3s   0.19   1.00   0.00     12.0      35
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(vpn)          +2h   0.23   1.00   0.00     19.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   7  service_scan(vpn)         +1h,+3s   0.25   1.00   0.00     22.0      31
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      30
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      29
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      27
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      26
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  15  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  16  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  17  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  18  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  19  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  20  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  21  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  22  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  23  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  24  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  25  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  26  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  27  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  28  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0      10
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  29  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  30  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  31  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  32  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  33  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  34  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  35  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  36  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  37  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0
  38  host_discovery(dmz)            —   0.25   1.00   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R7
      scan_duration_ms=0

Finished: 38 steps, critical=0.00, service=1.00, reason=budget_exhausted
```
