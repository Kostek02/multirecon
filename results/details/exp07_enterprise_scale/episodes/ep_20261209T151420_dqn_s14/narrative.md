# Episode narrative: ep_20261209T151420_dqn_s14

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 14
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.0303 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.2338 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=29.2873 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=4.7663 | — |
| 7 | host_discovery(server) | 7 | 0.25 | Q margin=1.8751 | — |
| 8 | pivot(host24) | 1 | 0.25 | Q margin=1.3286 | — |
| 9 | service_scan(server) | 9 | 0.50 | Q margin=5.2253 | — |
| 10 | service_scan(db) | 9 | 0.75 | Q margin=1.7114 | — |
| 11 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.7722 | redundant |
| 12 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.7512 | redundant |
| 13 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.6741 | redundant |
| 14 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.5694 | redundant |
| 15 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.4728 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2925 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.2918 | redundant |
| 18 | service_scan(db) | 0 | 0.75 | Q margin=0.3043 | redundant |
| 19 | host_discovery(db) | 0 | 0.75 | Q margin=0.4618 | redundant |

## ASCII summary

```
Episode: ep_20261209T151420_dqn_s14  strategy=dqn  seed=14  backend=stochastic_fixture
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
   3  service_scan(vpn)         +4h,+4s   0.19   1.00   0.00     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  service_scan(mgmt)        +5h,+5s   0.29   1.00   0.25     72.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.29   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.58   1.00   0.25     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.25     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)      +1h,+8s   0.60   1.00   0.50     47.0      23
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  10  service_scan(db)          +4h,+4s,+1net   0.69   1.00   0.75     72.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  subnet_discovery(mgmt)         —   0.69   1.00   0.75     -4.0      18
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  subnet_discovery(mgmt)         —   0.69   1.00   0.75     -4.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(mgmt)         —   0.69   1.00   0.75     -4.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(mgmt)         —   0.69   1.00   0.75     -4.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(mgmt)         —   0.69   1.00   0.75     -4.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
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
