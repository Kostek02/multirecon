# Episode narrative: ep_20261209T151432_dqn_s73

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 73
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 6 | 0.25 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=20.2746 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=2.679 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=1.3373 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=4.7879 | — |
| 9 | service_scan(mgmt) | 4 | 0.50 | Q margin=0.456 | — |
| 10 | service_scan(server) | 9 | 0.50 | Q margin=1.6037 | — |
| 11 | service_scan(db) | 6 | 0.50 | Q margin=2.4707 | — |
| 12 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.6995 | redundant |
| 13 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.6893 | redundant |
| 14 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.5741 | redundant |
| 15 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.5633 | redundant |
| 16 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.0492 | redundant |
| 17 | service_scan(db) | 3 | 0.75 | Q margin=0.2624 | — |
| 18 | service_scan(db) | 0 | 0.75 | Q margin=0.3075 | redundant |
| 19 | host_discovery(db) | 0 | 0.75 | Q margin=0.3275 | redundant |

## ASCII summary

```
Episode: ep_20261209T151432_dqn_s73  strategy=dqn  seed=73  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +3h,+3s   0.27   1.00   0.25     42.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.40   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.54   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.54   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(mgmt)        +2h,+2s   0.58   1.00   0.50     27.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(server)      +1h,+8s   0.60   1.00   0.50     47.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
  11  service_scan(db)          +3h,+3s   0.67   1.00   0.50     42.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  12  subnet_discovery(mgmt)         —   0.67   1.00   0.50     -4.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(mgmt)         —   0.67   1.00   0.50     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(mgmt)         —   0.67   1.00   0.50     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(mgmt)         —   0.67   1.00   0.50     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(mgmt)         —   0.67   1.00   0.50     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)          +1h,+1s,+1net   0.69   1.00   0.75     27.0       4
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  18  service_scan(db)               —   0.69   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
