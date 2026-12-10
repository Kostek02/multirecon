# Episode narrative: ep_20261209T151344_heuristic_s59

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 59
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 8 | 0.00 | R3 | cat=0.0 |
| 3 | pivot(host02) | 2 | 0.00 | R2 | cat=0.6667 |
| 4 | host_discovery(mgmt) | 4 | 0.00 | R4 | cat=0.6667 |
| 5 | service_scan(mgmt) | 4 | 0.00 | R3 | cat=0.6667 |
| 6 | host_discovery(vpn) | 4 | 0.00 | R4 | cat=0.6667 |
| 7 | pivot(host07) | 2 | 0.00 | R2 | cat=0.6667 |
| 8 | service_scan(vpn) | 3 | 0.00 | R3 | cat=0.6667 |
| 9 | service_scan(vpn) | 1 | 0.00 | R3 | cat=0.6667 |
| 10 | host_discovery(server) | 8 | 0.25 | R4 | cat=0.6667 |
| 11 | pivot(host24) | 1 | 0.25 | R2 | cat=0.6667 |
| 12 | service_scan(server) | 7 | 0.25 | R3 | cat=0.6667 |
| 13 | service_scan(server) | 1 | 0.25 | R3 | cat=0.6667 |
| 14 | host_discovery(db) | 4 | 0.50 | R4 | cat=0.6667 |
| 15 | service_scan(db) | 2 | 0.50 | R3 | cat=0.6667 |
| 16 | host_discovery(user) | 6 | 0.50 | R4 | cat=0.6667 |
| 17 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 18 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 19 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 20 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 21 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 22 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 23 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 24 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 25 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 26 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 27 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |
| 28 | host_discovery(db) | 0 | 0.50 | R6 | redundant, cat=0.6667 |

## ASCII summary

```
Episode: ep_20261209T151344_heuristic_s59  strategy=heuristic  seed=59  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +4h   0.08   1.00   0.00     39.0      44
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+6s   0.12   1.00   0.00     47.0      41
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      heuristic_rule=R3
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      39
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   4  host_discovery(mgmt)         +4h   0.21   1.00   0.00     39.0      38
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(mgmt)           +4s   0.21   1.00   0.00     17.0      35
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(vpn)          +4h   0.29   1.00   0.00     39.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.29   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   8  service_scan(vpn)            +3s   0.29   1.00   0.00     12.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   9  service_scan(vpn)            +1s   0.29   1.00   0.00      2.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  10  host_discovery(server)       +8h   0.46   1.00   0.25     79.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      heuristic_rule=R4
      scan_duration_ms=0
  11  pivot(host24)              +1net   0.46   1.00   0.25     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  12  service_scan(server)         +7s   0.46   1.00   0.25     32.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
  13  service_scan(server)         +1s   0.46   1.00   0.25      2.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  14  host_discovery(db)           +4h   0.54   1.00   0.50     39.0      16
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
  15  service_scan(db)             +2s   0.54   1.00   0.50      7.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
  16  host_discovery(user)         +6h   0.67   1.00   0.50     59.0      12
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  17  host_discovery(db)             —   0.67   1.00   0.50     -3.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  18  host_discovery(db)             —   0.67   1.00   0.50     -3.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  19  host_discovery(db)             —   0.67   1.00   0.50     -3.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  20  host_discovery(db)             —   0.67   1.00   0.50     -3.0       8
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  21  host_discovery(db)             —   0.67   1.00   0.50     -3.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  22  host_discovery(db)             —   0.67   1.00   0.50     -3.0       6
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  23  host_discovery(db)             —   0.67   1.00   0.50     -3.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  24  host_discovery(db)             —   0.67   1.00   0.50     -3.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  25  host_discovery(db)             —   0.67   1.00   0.50     -3.0       3
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  26  host_discovery(db)             —   0.67   1.00   0.50     -3.0       2
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  27  host_discovery(db)             —   0.67   1.00   0.50     -3.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  28  host_discovery(db)             —   0.67   1.00   0.50     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 28 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
