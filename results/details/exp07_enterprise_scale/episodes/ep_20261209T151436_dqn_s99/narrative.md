# Episode narrative: ep_20261209T151436_dqn_s99

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 99
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=7.3194 | — |
| 5 | host_discovery(vpn) | 0 | 0.25 | Q margin=0.5488 | redundant |
| 6 | host_discovery(vpn) | 1 | 0.25 | Q margin=0.2562 | — |
| 7 | pivot(host07) | 2 | 0.25 | Q margin=26.8446 | — |
| 8 | service_scan(user) | 12 | 0.25 | Q margin=4.7815 | — |
| 9 | host_discovery(server) | 8 | 0.50 | Q margin=1.7238 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=7.4797 | — |
| 11 | service_scan(user) | 0 | 0.50 | Q margin=1.3223 | redundant |
| 12 | service_scan(user) | 4 | 0.50 | Q margin=0.9134 | — |
| 13 | service_scan(server) | 6 | 0.50 | Q margin=0.9289 | — |
| 14 | service_scan(db) | 9 | 0.75 | Q margin=2.2071 | — |
| 15 | service_scan(vpn) | 1 | 0.75 | Q margin=1.4953 | — |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3168 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3075 | redundant |
| 18 | service_scan(db) | 0 | 0.75 | Q margin=0.2273 | redundant |

## ASCII summary

```
Episode: ep_20261209T151436_dqn_s99  strategy=dqn  seed=99  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +5h,+5s   0.29   1.00   0.25     72.0      34
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  host_discovery(vpn)            —   0.29   1.00   0.25     -3.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(vpn)          +1h   0.31   1.00   0.25      9.0      32
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.31   1.00   0.25     68.0      30
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   8  service_scan(user)        +6h,+6s   0.44   1.00   0.25     87.0      27
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   9  host_discovery(server)       +8h   0.60   1.00   0.50     79.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.60   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(user)             —   0.60   1.00   0.50     -5.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(user)        +2h,+2s   0.65   1.00   0.50     27.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  13  service_scan(server)         +6s   0.65   1.00   0.50     27.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  14  service_scan(db)          +4h,+4s,+1net   0.73   1.00   0.75     72.0      12
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  15  service_scan(vpn)            +1s   0.73   1.00   0.75      2.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  16  service_scan(db)               —   0.73   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.73   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  service_scan(db)               —   0.73   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
