# Episode narrative: ep_20261209T151342_heuristic_s44

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 44
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 5 | 0.00 | R4 | cat=0.0 |
| 2 | service_scan(dmz) | 6 | 0.00 | R3 | cat=0.0 |
| 3 | pivot(host02) | 2 | 0.00 | R2 | cat=0.3333 |
| 4 | service_scan(dmz) | 1 | 0.00 | R3 | cat=0.3333 |
| 5 | host_discovery(mgmt) | 4 | 0.25 | R4 | cat=0.6667 |
| 6 | service_scan(mgmt) | 6 | 0.25 | R3 | cat=0.6667 |
| 7 | host_discovery(vpn) | 4 | 0.25 | R4 | cat=0.6667 |
| 8 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 9 | service_scan(vpn) | 4 | 0.25 | R3 | cat=0.6667 |
| 10 | host_discovery(server) | 8 | 0.50 | R4 | cat=0.6667 |
| 11 | pivot(host24) | 1 | 0.50 | R2 | cat=0.6667 |
| 12 | service_scan(server) | 8 | 0.50 | R3 | cat=0.6667 |
| 13 | host_discovery(db) | 4 | 0.75 | R4 | cat=0.6667 |
| 14 | service_scan(db) | 5 | 0.75 | R3 | cat=0.6667 |
| 15 | stop | 0 | 0.75 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151342_heuristic_s44  strategy=heuristic  seed=44  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +5h   0.10   1.00   0.00     49.0      44
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+5s   0.12   1.00   0.00     32.0      41
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      39
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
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
   6  service_scan(mgmt)        +1h,+5s   0.23   1.00   0.25     32.0      32
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      heuristic_rule=R3
      scan_duration_ms=0
   7  host_discovery(vpn)          +4h   0.31   1.00   0.25     39.0      31
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
   8  pivot(host07)              +2net   0.31   1.00   0.25     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   9  service_scan(vpn)            +4s   0.31   1.00   0.25     17.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
  10  host_discovery(server)       +8h   0.48   1.00   0.50     79.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      heuristic_rule=R4
      scan_duration_ms=0
  11  pivot(host24)              +1net   0.48   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  12  service_scan(server)         +8s   0.48   1.00   0.50     37.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=8
      heuristic_rule=R3
      scan_duration_ms=0
  13  host_discovery(db)           +4h   0.56   1.00   0.75     39.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
  14  service_scan(db)          +4s,+1net   0.56   1.00   0.75     32.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
  15  stop                           —   0.56   1.00   0.75      0.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=0.75 steps_after_critical=None

Finished: 15 steps, critical=0.75, service=1.00, reason=stop
```
