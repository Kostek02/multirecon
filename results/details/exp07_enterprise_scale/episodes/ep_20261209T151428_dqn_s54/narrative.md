# Episode narrative: ep_20261209T151428_dqn_s54

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 54
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=25.0472 | — |
| 3 | service_scan(vpn) | 4 | 0.00 | Q margin=2.0511 | — |
| 4 | service_scan(mgmt) | 8 | 0.25 | Q margin=1.7069 | — |
| 5 | host_discovery(vpn) | 2 | 0.25 | Q margin=2.5002 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=21.3275 | — |
| 7 | service_scan(user) | 0 | 0.25 | Q margin=5.122 | redundant |
| 8 | service_scan(user) | 12 | 0.25 | Q margin=4.9756 | — |
| 9 | service_scan(server) | 14 | 0.50 | Q margin=2.0286 | — |
| 10 | host_discovery(server) | 1 | 0.50 | Q margin=0.89 | — |
| 11 | pivot(host24) | 1 | 0.50 | Q margin=6.2185 | — |
| 12 | service_scan(db) | 9 | 0.75 | Q margin=0.3636 | — |
| 13 | service_scan(mgmt) | 2 | 0.75 | Q margin=2.6093 | — |
| 14 | service_scan(vpn) | 2 | 0.75 | Q margin=1.4459 | — |
| 15 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.4112 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3168 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.2939 | redundant |
| 18 | host_discovery(db) | 0 | 0.75 | Q margin=0.1861 | redundant |

## ASCII summary

```
Episode: ep_20261209T151428_dqn_s54  strategy=dqn  seed=54  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.10   1.00   0.00     72.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.10   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(vpn)         +2h,+2s   0.15   1.00   0.00     27.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   4  service_scan(mgmt)        +4h,+4s   0.23   1.00   0.25     57.0      34
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   5  host_discovery(vpn)          +2h   0.27   1.00   0.25     19.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.27   1.00   0.25     68.0      31
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)             —   0.27   1.00   0.25     -5.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(user)        +6h,+6s   0.40   1.00   0.25     87.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   9  service_scan(server)      +7h,+7s   0.54   1.00   0.50    102.0      22
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=14
      scan_duration_ms=0
  10  host_discovery(server)       +1h   0.56   1.00   0.50      9.0      21
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  11  pivot(host24)              +1net   0.56   1.00   0.50     33.0      19
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  12  service_scan(db)          +4h,+4s,+1net   0.65   1.00   0.75     72.0      16
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  13  service_scan(mgmt)        +1h,+1s   0.67   1.00   0.75     12.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(vpn)            +2s   0.67   1.00   0.75      7.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  15  service_scan(mgmt)             —   0.67   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.67   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.67   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)             —   0.67   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
