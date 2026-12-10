# Episode narrative: ep_20261209T151349_heuristic_s91

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 91
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 5 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(host02) | 2 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 6 | 0.00 | R3 | cat=0.0 |
| 4 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.6667 |
| 5 | host_discovery(mgmt) | 4 | 0.25 | R4 | cat=0.6667 |
| 6 | service_scan(mgmt) | 5 | 0.25 | R3 | cat=0.6667 |
| 7 | service_scan(mgmt) | 1 | 0.25 | R3 | cat=0.6667 |
| 8 | host_discovery(vpn) | 4 | 0.25 | R4 | cat=0.6667 |
| 9 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 10 | service_scan(vpn) | 3 | 0.25 | R3 | cat=0.6667 |
| 11 | service_scan(vpn) | 1 | 0.25 | R3 | cat=0.6667 |
| 12 | host_discovery(server) | 6 | 0.50 | R4 | cat=0.6667 |
| 13 | service_scan(server) | 8 | 0.50 | R3 | cat=0.6667 |
| 14 | host_discovery(user) | 6 | 0.50 | R4 | cat=0.6667 |
| 15 | host_discovery(user) | 1 | 0.50 | R6 | cat=0.6667 |
| 16 | host_discovery(user) | 1 | 0.50 | R6 | cat=0.6667 |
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
Episode: ep_20261209T151349_heuristic_s91  strategy=heuristic  seed=91  backend=stochastic_fixture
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
   3  service_scan(dmz)         +1h,+5s   0.12   1.00   0.00     32.0      39
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   4  service_scan(dmz)            +1s   0.12   1.00   0.00      2.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   5  host_discovery(mgmt)         +4h   0.21   1.00   0.25     39.0      35
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   6  service_scan(mgmt)        +1h,+4s   0.23   1.00   0.25     27.0      32
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   7  service_scan(mgmt)           +1s   0.23   1.00   0.25      2.0      29
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(vpn)          +4h   0.31   1.00   0.25     39.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   9  pivot(host07)              +2net   0.31   1.00   0.25     68.0      26
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
  10  service_scan(vpn)            +3s   0.31   1.00   0.25     12.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
  11  service_scan(vpn)            +1s   0.31   1.00   0.25      2.0      20
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  12  host_discovery(server)       +6h   0.44   1.00   0.50     59.0      19
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  13  service_scan(server)      +1h,+7s   0.46   1.00   0.50     42.0      16
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      heuristic_rule=R3
      scan_duration_ms=0
  14  host_discovery(user)         +6h   0.58   1.00   0.50     59.0      15
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  15  host_discovery(user)         +1h   0.60   1.00   0.50      9.0      14
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R6
      scan_duration_ms=0
  16  host_discovery(user)         +1h   0.62   1.00   0.50      9.0      13
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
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
