# Episode narrative: ep_20261209T151433_dqn_s81

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 81
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 6 | 0.25 | Q margin=7.3194 | — |
| 5 | host_discovery(vpn) | 1 | 0.25 | Q margin=0.3755 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=14.4887 | — |
| 7 | service_scan(user) | 12 | 0.25 | Q margin=1.1168 | — |
| 8 | service_scan(server) | 14 | 0.50 | Q margin=2.4098 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=6.4865 | — |
| 10 | service_scan(db) | 7 | 0.75 | Q margin=6.2297 | — |
| 11 | service_scan(mgmt) | 2 | 0.75 | Q margin=5.724 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=2.5197 | — |
| 13 | service_scan(vpn) | 1 | 0.75 | Q margin=1.6376 | — |
| 14 | service_scan(db) | 2 | 0.75 | Q margin=0.2924 | — |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=0.3292 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3988 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.3977 | redundant |

## ASCII summary

```
Episode: ep_20261209T151433_dqn_s81  strategy=dqn  seed=81  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +6h,+6s   0.12   1.00   0.00     87.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.12   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(vpn)         +3h,+3s   0.19   1.00   0.00     42.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(mgmt)        +3h,+3s   0.25   1.00   0.25     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   5  host_discovery(vpn)          +1h   0.27   1.00   0.25      9.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.27   1.00   0.25     68.0      31
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +6h,+6s   0.40   1.00   0.25     87.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  service_scan(server)      +7h,+7s   0.54   1.00   0.50    102.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=14
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.54   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(db)          +3h,+3s,+1net   0.60   1.00   0.75     57.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  11  service_scan(mgmt)        +1h,+1s   0.62   1.00   0.75     12.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.65   1.00   0.75     12.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(vpn)            +1s   0.65   1.00   0.75      2.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  14  service_scan(db)          +1h,+1s   0.67   1.00   0.75     12.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.67   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
