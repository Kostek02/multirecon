# Episode narrative: ep_20261209T151344_heuristic_s55

- **Strategy:** heuristic
- **Scenario:** apex_enterprise_v1
- **Seed:** 55
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 5 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(host02) | 2 | 0.00 | R2 | cat=0.0 |
| 3 | service_scan(dmz) | 5 | 0.00 | R3 | cat=0.0 |
| 4 | host_discovery(mgmt) | 5 | 0.25 | R4 | cat=0.3333 |
| 5 | service_scan(mgmt) | 5 | 0.25 | R3 | cat=0.3333 |
| 6 | host_discovery(vpn) | 3 | 0.25 | R4 | cat=0.6667 |
| 7 | pivot(host07) | 2 | 0.25 | R2 | cat=0.6667 |
| 8 | service_scan(vpn) | 5 | 0.25 | R3 | cat=0.6667 |
| 9 | host_discovery(server) | 8 | 0.50 | R4 | cat=0.6667 |
| 10 | pivot(host24) | 1 | 0.50 | R2 | cat=0.6667 |
| 11 | service_scan(server) | 8 | 0.50 | R3 | cat=0.6667 |
| 12 | host_discovery(db) | 4 | 0.75 | R4 | cat=0.6667 |
| 13 | service_scan(db) | 3 | 0.75 | R3 | cat=0.6667 |
| 14 | service_scan(db) | 2 | 0.75 | R3 | cat=0.6667 |
| 15 | stop | 0 | 0.75 | R1 | cat=1.0 |

## ASCII summary

```
Episode: ep_20261209T151344_heuristic_s55  strategy=heuristic  seed=55  backend=stochastic_fixture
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
   3  service_scan(dmz)            +5s   0.10   1.00   0.00     22.0      39
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   4  host_discovery(mgmt)         +5h   0.21   1.00   0.25     49.0      38
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=5
      heuristic_rule=R4
      scan_duration_ms=0
   5  service_scan(mgmt)           +5s   0.21   1.00   0.25     22.0      35
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   6  host_discovery(vpn)          +3h   0.27   1.00   0.25     29.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R4
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R2
   8  service_scan(vpn)         +1h,+4s   0.29   1.00   0.25     27.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=5
      heuristic_rule=R3
      scan_duration_ms=0
   9  host_discovery(server)       +8h   0.46   1.00   0.50     79.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      heuristic_rule=R4
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.46   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
  11  service_scan(server)         +8s   0.46   1.00   0.50     37.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=8
      heuristic_rule=R3
      scan_duration_ms=0
  12  host_discovery(db)           +4h   0.54   1.00   0.75     39.0      22
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      heuristic_rule=R4
      scan_duration_ms=0
  13  service_scan(db)             +3s   0.54   1.00   0.75     12.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      heuristic_rule=R3
      scan_duration_ms=0
  14  service_scan(db)          +1s,+1net   0.54   1.00   0.75     17.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R3
      scan_duration_ms=0
  15  stop                           —   0.54   1.00   0.75      0.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R1
      stopping: crit=0.75 steps_after_critical=None

Finished: 15 steps, critical=0.75, service=1.00, reason=stop
```
