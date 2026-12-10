# Episode narrative: ep_20261209T151337_heuristic_s13

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 13
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 6 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(host02) | 2 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 6 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(mgmt) | 0 | 0.00 | R4 | redundant, cat=0.6667 |
| 5 | host_discovery(mgmt) | 4 | 0.25 | R4 | cat=0.6667 |
| 6 | service_scan(mgmt) | 6 | 0.25 | R3 | cat=0.6667 |
| 7 | host_discovery(vpn) | 4 | 0.25 | R4 | cat=0.6667 |
| 8 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 9 | service_scan(vpn) | 3 | 0.25 | R3 | cat=0.6667 |
| 10 | service_scan(vpn) | 1 | 0.25 | R3 | cat=0.6667 |
| 11 | host_discovery(server) | 8 | 0.50 | R4 | cat=0.6667 |
| 12 | pivot(host24) | 1 | 0.50 | R2 | cat=0.6667 |
| 13 | service_scan(server) | 6 | 0.50 | R3 | cat=0.6667 |
| 14 | service_scan(server) | 2 | 0.50 | R3 | cat=0.6667 |
| 15 | host_discovery(db) | 4 | 0.75 | R4 | cat=0.6667 |
| 16 | host_discovery(user) | 8 | 0.75 | R4 | cat=0.6667 |
| 17 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 18 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 19 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 20 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 21 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 22 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 23 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 24 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 25 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 26 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 27 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 28 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 29 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |
| 30 | host_discovery(db) | 0 | 0.75 | R6 | redundant, cat=0.6667 |

## ASCII summary

```
Episode: ep_20261209T151337_heuristic_s13  strategy=heuristic  seed=13  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +6h   0.12   1.00   0.00     59.0      44
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.12   1.00   0.00     68.0      42
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   3  service_scan(dmz)            +6s   0.12   1.00   0.00     27.0      39
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(mgmt)           —   0.12   1.00   0.00     -3.0      38
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R4
      scan_duration_ms=0
   5  host_discovery(mgmt)         +4h   0.21   1.00   0.25     39.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   6  service_scan(mgmt)        +1h,+5s   0.23   1.00   0.25     32.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   7  host_discovery(vpn)          +4h   0.31   1.00   0.25     39.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   8  pivot(host07)              +2net   0.31   1.00   0.25     68.0      31
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   9  service_scan(vpn)            +3s   0.31   1.00   0.25     12.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
  10  service_scan(vpn)            +1s   0.31   1.00   0.25      2.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  11  host_discovery(server)       +8h   0.48   1.00   0.50     79.0      24
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      heuristic_rule=R4
      scan_duration_ms=0
  12  pivot(host24)              +1net   0.48   1.00   0.50     33.0      22
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  13  service_scan(server)         +6s   0.48   1.00   0.50     27.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
  14  service_scan(server)         +2s   0.48   1.00   0.50      7.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
  15  host_discovery(db)           +4h   0.56   1.00   0.75     39.0      15
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
  16  host_discovery(user)         +8h   0.73   1.00   0.75     79.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=8
      heuristic_rule=R4
      scan_duration_ms=0
  17  host_discovery(db)             —   0.73   1.00   0.75     -3.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  18  host_discovery(db)             —   0.73   1.00   0.75     -3.0      12
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  19  host_discovery(db)             —   0.73   1.00   0.75     -3.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  20  host_discovery(db)             —   0.73   1.00   0.75     -3.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  21  host_discovery(db)             —   0.73   1.00   0.75     -3.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  22  host_discovery(db)             —   0.73   1.00   0.75     -3.0       8
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  23  host_discovery(db)             —   0.73   1.00   0.75     -3.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  24  host_discovery(db)             —   0.73   1.00   0.75     -3.0       6
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  25  host_discovery(db)             —   0.73   1.00   0.75     -3.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  26  host_discovery(db)             —   0.73   1.00   0.75     -3.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  27  host_discovery(db)             —   0.73   1.00   0.75     -3.0       3
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  28  host_discovery(db)             —   0.73   1.00   0.75     -3.0       2
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  29  host_discovery(db)             —   0.73   1.00   0.75     -3.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  30  host_discovery(db)             —   0.73   1.00   0.75     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 30 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
