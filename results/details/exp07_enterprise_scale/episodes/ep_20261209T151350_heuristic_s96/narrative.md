# Episode narrative: ep_20261209T151350_heuristic_s96

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 5 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(host02) | 2 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 7 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(mgmt) | 3 | 0.25 | R4 | cat=0.6667 |
| 5 | service_scan(mgmt) | 7 | 0.25 | R3 | cat=0.6667 |
| 6 | host_discovery(vpn) | 3 | 0.25 | R4 | cat=0.6667 |
| 7 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 8 | service_scan(vpn) | 5 | 0.25 | R3 | cat=0.6667 |
| 9 | host_discovery(server) | 6 | 0.50 | R4 | cat=0.6667 |
| 10 | service_scan(server) | 7 | 0.50 | R3 | cat=0.6667 |
| 11 | service_scan(server) | 1 | 0.50 | R3 | cat=0.6667 |
| 12 | host_discovery(user) | 8 | 0.50 | R4 | cat=0.6667 |
| 13 | service_scan(user) | 7 | 0.50 | R3 | cat=0.6667 |
| 14 | service_scan(user) | 0 | 0.50 | R3 | redundant, cat=0.6667 |
| 15 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 16 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 17 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 18 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 19 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 20 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 21 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 22 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 23 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 24 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 25 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 26 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 27 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 28 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 29 | host_discovery(user) | 0 | 0.50 | R6 | redundant, cat=0.6667 |

## ASCII summary

```
Episode: ep_20261209T151350_heuristic_s96  strategy=heuristic  seed=96  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +5h   0.10   1.00   0.00     49.0      44
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.10   1.00   0.00     68.0      42
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   3  service_scan(dmz)         +1h,+6s   0.12   1.00   0.00     37.0      39
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(mgmt)         +3h   0.19   1.00   0.25     29.0      38
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(mgmt)        +2h,+5s   0.23   1.00   0.25     42.0      35
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(vpn)          +3h   0.29   1.00   0.25     29.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.29   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   8  service_scan(vpn)         +1h,+4s   0.31   1.00   0.25     27.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   9  host_discovery(server)       +6h   0.44   1.00   0.50     59.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  10  service_scan(server)      +1h,+6s   0.46   1.00   0.50     37.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
  11  service_scan(server)         +1s   0.46   1.00   0.50      2.0      22
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  12  host_discovery(user)         +8h   0.62   1.00   0.50     79.0      21
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      heuristic_rule=R4
      scan_duration_ms=0
  13  service_scan(user)           +7s   0.62   1.00   0.50     32.0      18
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
  14  service_scan(user)             —   0.62   1.00   0.50     -5.0      15
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
  15  host_discovery(user)           —   0.62   1.00   0.50     -3.0      14
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  16  host_discovery(user)           —   0.62   1.00   0.50     -3.0      13
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  17  host_discovery(user)           —   0.62   1.00   0.50     -3.0      12
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  18  host_discovery(user)           —   0.62   1.00   0.50     -3.0      11
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  19  host_discovery(user)           —   0.62   1.00   0.50     -3.0      10
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  20  host_discovery(user)           —   0.62   1.00   0.50     -3.0       9
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  21  host_discovery(user)           —   0.62   1.00   0.50     -3.0       8
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  22  host_discovery(user)           —   0.62   1.00   0.50     -3.0       7
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  23  host_discovery(user)           —   0.62   1.00   0.50     -3.0       6
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  24  host_discovery(user)           —   0.62   1.00   0.50     -3.0       5
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  25  host_discovery(user)           —   0.62   1.00   0.50     -3.0       4
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  26  host_discovery(user)           —   0.62   1.00   0.50     -3.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  27  host_discovery(user)           —   0.62   1.00   0.50     -3.0       2
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  28  host_discovery(user)           —   0.62   1.00   0.50     -3.0       1
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  29  host_discovery(user)           —   0.62   1.00   0.50     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 29 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
