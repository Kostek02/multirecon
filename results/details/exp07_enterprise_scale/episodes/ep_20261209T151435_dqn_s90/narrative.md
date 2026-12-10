# Episode narrative: ep_20261209T151435_dqn_s90

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 90
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=31.2888 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=4.9739 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=2.0116 | — |
| 8 | service_scan(server) | 7 | 0.50 | Q margin=2.1461 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=3.5342 | — |
| 10 | subnet_discovery(db) | 3 | 0.75 | Q margin=1.1042 | — |
| 11 | service_scan(db) | 6 | 0.75 | Q margin=2.7962 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=1.0625 | redundant |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=1.401 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.6771 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=1.6898 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=0.8691 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3652 | redundant |

## ASCII summary

```
Episode: ep_20261209T151435_dqn_s90  strategy=dqn  seed=90  backend=stochastic_fixture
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
   3  service_scan(vpn)         +4h,+4s   0.21   1.00   0.00     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  service_scan(mgmt)        +5h,+5s   0.31   1.00   0.25     72.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.31   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.46   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.60   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  service_scan(server)      +1h,+6s   0.62   1.00   0.50     37.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.62   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  subnet_discovery(db)         +3h   0.69   1.00   0.75     28.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  11  service_scan(db)          +1h,+4s,+1net   0.71   1.00   0.75     42.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.71   1.00   0.75     -5.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.71   1.00   0.75     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.71   1.00   0.75     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.71   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.71   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.71   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
