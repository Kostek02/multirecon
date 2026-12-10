# Episode narrative: ep_20261209T151419_dqn_s8

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 8
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=20.8641 | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.4815 | — |
| 4 | service_scan(vpn) | 6 | 0.25 | Q margin=0.9665 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=15.8945 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=6.132 | — |
| 7 | host_discovery(server) | 5 | 0.50 | Q margin=2.1062 | — |
| 8 | host_discovery(server) | 2 | 0.50 | Q margin=0.013 | — |
| 9 | service_scan(server) | 8 | 0.50 | Q margin=2.8067 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=3.3259 | — |
| 11 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.7311 | redundant |
| 12 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.5906 | redundant |
| 13 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.4519 | redundant |
| 14 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.4314 | redundant |
| 15 | service_scan(db) | 9 | 0.75 | Q margin=0.154 | — |
| 16 | service_scan(vpn) | 2 | 0.75 | Q margin=1.0099 | — |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=0.1143 | redundant |
| 18 | service_scan(vpn) | 0 | 0.75 | Q margin=0.6414 | redundant |
| 19 | service_scan(db) | 0 | 0.75 | Q margin=0.2982 | redundant |
| 20 | service_scan(db) | 0 | 0.75 | Q margin=0.298 | redundant |

## ASCII summary

```
Episode: ep_20261209T151419_dqn_s8  strategy=dqn  seed=8  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.08   1.00   0.00     57.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.08   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(mgmt)        +5h,+5s   0.19   1.00   0.25     72.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   4  service_scan(vpn)         +3h,+3s   0.25   1.00   0.25     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.40   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +5h   0.50   1.00   0.50     49.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
   8  host_discovery(server)       +2h   0.54   1.00   0.50     19.0      27
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   9  service_scan(server)      +1h,+7s   0.56   1.00   0.50     42.0      24
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.56   1.00   0.50     33.0      22
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)          +4h,+4s,+1net   0.65   1.00   0.75     72.0      15
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  16  service_scan(vpn)         +1h,+1s   0.67   1.00   0.75     12.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  service_scan(db)               —   0.67   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  service_scan(db)               —   0.67   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 20 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
