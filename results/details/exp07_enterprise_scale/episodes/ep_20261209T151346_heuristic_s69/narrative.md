# Episode narrative: ep_20261209T151346_heuristic_s69

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 69
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 5 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(host02) | 2 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 7 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(mgmt) | 5 | 0.25 | R4 | cat=0.6667 |
| 5 | service_scan(mgmt) | 5 | 0.25 | R3 | cat=0.6667 |
| 6 | host_discovery(vpn) | 4 | 0.25 | R4 | cat=0.6667 |
| 7 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 8 | service_scan(vpn) | 4 | 0.25 | R3 | cat=0.6667 |
| 9 | host_discovery(server) | 7 | 0.50 | R4 | cat=0.6667 |
| 10 | pivot(host24) | 1 | 0.50 | R2 | cat=0.6667 |
| 11 | service_scan(server) | 8 | 0.50 | R3 | cat=0.6667 |
| 12 | service_scan(server) | 1 | 0.50 | R3 | cat=0.6667 |
| 13 | host_discovery(db) | 2 | 0.75 | R4 | cat=0.6667 |
| 14 | service_scan(db) | 7 | 0.75 | R3 | cat=0.6667 |
| 15 | stop | 0 | 0.75 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151346_heuristic_s69  strategy=heuristic  seed=69  backend=stochastic_fixture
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
   4  host_discovery(mgmt)         +5h   0.23   1.00   0.25     49.0      38
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(mgmt)           +5s   0.23   1.00   0.25     22.0      35
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(vpn)          +4h   0.31   1.00   0.25     39.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.31   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   8  service_scan(vpn)            +4s   0.31   1.00   0.25     17.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   9  host_discovery(server)       +7h   0.46   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      heuristic_rule=R4
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.46   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  11  service_scan(server)      +1h,+7s   0.48   1.00   0.50     42.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=8
      heuristic_rule=R3
      scan_duration_ms=0
  12  service_scan(server)         +1s   0.48   1.00   0.50      2.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
  13  host_discovery(db)           +2h   0.52   1.00   0.75     19.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
  14  service_scan(db)          +2h,+4s,+1net   0.56   1.00   0.75     52.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
  15  stop                           —   0.56   1.00   0.75      0.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=0.75 steps_after_critical=None

Finished: 15 steps, critical=0.75, service=1.00, reason=stop
```
