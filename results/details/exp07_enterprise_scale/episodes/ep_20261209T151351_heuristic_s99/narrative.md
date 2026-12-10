# Episode narrative: ep_20261209T151351_heuristic_s99

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 99
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 6 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(host02) | 2 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.0 |
| 4 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.3333 |
| 5 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.6667 |
| 6 | service_scan(dmz) | 0 | 0.00 | R3 | redundant, cat=0.6667 |
| 7 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.6667 |
| 8 | host_discovery(mgmt) | 5 | 0.25 | R4 | cat=0.6667 |
| 9 | service_scan(mgmt) | 5 | 0.25 | R3 | cat=0.6667 |
| 10 | host_discovery(vpn) | 3 | 0.25 | R4 | cat=0.6667 |
| 11 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 12 | service_scan(vpn) | 5 | 0.25 | R3 | cat=0.6667 |
| 13 | host_discovery(server) | 8 | 0.50 | R4 | cat=0.6667 |
| 14 | pivot(host24) | 1 | 0.50 | R2 | cat=0.6667 |
| 15 | host_discovery(db) | 4 | 0.75 | R4 | cat=0.6667 |
| 16 | host_discovery(user) | 6 | 0.75 | R4 | cat=0.6667 |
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

## ASCII summary

```
Episode: ep_20261209T151351_heuristic_s99  strategy=heuristic  seed=99  backend=stochastic_fixture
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
   3  service_scan(dmz)            +4s   0.12   1.00   0.00     17.0      39
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   4  service_scan(dmz)            +1s   0.12   1.00   0.00      2.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   5  service_scan(dmz)              —   0.12   1.00   0.00     -5.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   6  service_scan(dmz)              —   0.12   1.00   0.00     -5.0      30
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R3
      scan_duration_ms=0
   7  service_scan(dmz)            +1s   0.12   1.00   0.00      2.0      27
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   8  host_discovery(mgmt)         +5h   0.23   1.00   0.25     49.0      26
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   9  service_scan(mgmt)           +5s   0.23   1.00   0.25     22.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
  10  host_discovery(vpn)          +3h   0.29   1.00   0.25     29.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
  11  pivot(host07)              +2net   0.29   1.00   0.25     68.0      20
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
  12  service_scan(vpn)         +1h,+4s   0.31   1.00   0.25     27.0      17
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
  13  host_discovery(server)       +8h   0.48   1.00   0.50     79.0      16
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      heuristic_rule=R4
      scan_duration_ms=0
  14  pivot(host24)              +1net   0.48   1.00   0.50     33.0      14
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  15  host_discovery(db)           +4h   0.56   1.00   0.75     39.0      13
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
  16  host_discovery(user)         +6h   0.69   1.00   0.75     59.0      12
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  17  host_discovery(db)             —   0.69   1.00   0.75     -3.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  18  host_discovery(db)             —   0.69   1.00   0.75     -3.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  19  host_discovery(db)             —   0.69   1.00   0.75     -3.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  20  host_discovery(db)             —   0.69   1.00   0.75     -3.0       8
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  21  host_discovery(db)             —   0.69   1.00   0.75     -3.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  22  host_discovery(db)             —   0.69   1.00   0.75     -3.0       6
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  23  host_discovery(db)             —   0.69   1.00   0.75     -3.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  24  host_discovery(db)             —   0.69   1.00   0.75     -3.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  25  host_discovery(db)             —   0.69   1.00   0.75     -3.0       3
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  26  host_discovery(db)             —   0.69   1.00   0.75     -3.0       2
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  27  host_discovery(db)             —   0.69   1.00   0.75     -3.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  28  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 28 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
