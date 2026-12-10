# Episode narrative: ep_20261209T151424_dqn_s34

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 34
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=18.3258 | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | Q margin=3.0109 | — |
| 4 | host_discovery(vpn) | 4 | 0.25 | Q margin=0.8223 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=16.6072 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=4.4273 | — |
| 7 | host_discovery(server) | 8 | 0.50 | Q margin=1.4567 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=0.3171 | — |
| 9 | service_scan(server) | 6 | 0.50 | Q margin=7.103 | — |
| 10 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.4574 | redundant |
| 11 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.3233 | redundant |
| 12 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.3142 | redundant |
| 13 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.3143 | redundant |
| 14 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.2845 | redundant |
| 15 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.1689 | redundant |
| 16 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.4092 | redundant |
| 17 | service_scan(db) | 9 | 0.75 | Q margin=0.3646 | — |
| 18 | service_scan(vpn) | 3 | 0.75 | Q margin=2.3738 | — |
| 19 | service_scan(vpn) | 1 | 0.75 | Q margin=0.7369 | — |
| 20 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.8454 | redundant |
| 21 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.9749 | redundant |
| 22 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.4909 | redundant |

## ASCII summary

```
Episode: ep_20261209T151424_dqn_s34  strategy=dqn  seed=34  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.06   1.00   0.00     42.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.06   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(mgmt)        +5h,+5s   0.17   1.00   0.25     72.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   4  host_discovery(vpn)          +4h   0.25   1.00   0.25     39.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.25     68.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.40   1.00   0.25    102.0      31
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +8h   0.56   1.00   0.50     79.0      30
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.56   1.00   0.50     33.0      28
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)         +6s   0.56   1.00   0.50     27.0      25
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      24
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)          +4h,+4s,+1net   0.65   1.00   0.75     72.0      15
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  18  service_scan(vpn)            +3s   0.65   1.00   0.75     12.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  19  service_scan(vpn)            +1s   0.65   1.00   0.75      2.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  20  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  21  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  22  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 22 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
