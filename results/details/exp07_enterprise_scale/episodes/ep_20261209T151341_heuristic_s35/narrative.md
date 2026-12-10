# Episode narrative: ep_20261209T151341_heuristic_s35

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 35
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 4 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(host02) | 2 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 7 | 0.00 | R3 | cat=0.0 |
| 4 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.3333 |
| 5 | host_discovery(mgmt) | 5 | 0.25 | R4 | cat=0.6667 |
| 6 | service_scan(mgmt) | 3 | 0.25 | R3 | cat=0.6667 |
| 7 | service_scan(mgmt) | 2 | 0.25 | R3 | cat=0.6667 |
| 8 | host_discovery(vpn) | 4 | 0.25 | R4 | cat=0.6667 |
| 9 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 10 | service_scan(vpn) | 4 | 0.25 | R3 | cat=0.6667 |
| 11 | host_discovery(server) | 6 | 0.50 | R4 | cat=0.6667 |
| 12 | pivot(host24) | 1 | 0.50 | R2 | cat=0.6667 |
| 13 | service_scan(server) | 10 | 0.50 | R3 | cat=0.6667 |
| 14 | host_discovery(db) | 3 | 0.75 | R4 | cat=0.6667 |
| 15 | service_scan(db) | 6 | 0.75 | R3 | cat=0.6667 |
| 16 | stop | 0 | 0.75 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151341_heuristic_s35  strategy=heuristic  seed=35  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +4h   0.08   1.00   0.00     39.0      44
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.08   1.00   0.00     68.0      42
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   3  service_scan(dmz)         +2h,+5s   0.12   1.00   0.00     42.0      39
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=7
      heuristic_rule=R3
      scan_duration_ms=0
   4  service_scan(dmz)            +1s   0.12   1.00   0.00      2.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R3
      scan_duration_ms=0
   5  host_discovery(mgmt)         +5h   0.23   1.00   0.25     49.0      35
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   6  service_scan(mgmt)           +3s   0.23   1.00   0.25     12.0      32
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
   7  service_scan(mgmt)           +2s   0.23   1.00   0.25      7.0      29
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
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
  10  service_scan(vpn)            +4s   0.31   1.00   0.25     17.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
  11  host_discovery(server)       +6h   0.44   1.00   0.50     59.0      22
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      heuristic_rule=R4
      scan_duration_ms=0
  12  pivot(host24)              +1net   0.44   1.00   0.50     33.0      20
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  13  service_scan(server)      +2h,+8s   0.48   1.00   0.50     57.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=10
      heuristic_rule=R3
      scan_duration_ms=0
  14  host_discovery(db)           +3h   0.54   1.00   0.75     29.0      16
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
  15  service_scan(db)          +1h,+4s,+1net   0.56   1.00   0.75     42.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
  16  stop                           —   0.56   1.00   0.75      0.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=0.75 steps_after_critical=None

Finished: 16 steps, critical=0.75, service=1.00, reason=stop
```
