# Episode narrative: ep_20261209T151422_dqn_s23

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=5.4074 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.3844 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=24.308 | — |
| 7 | service_scan(user) | 16 | 0.25 | Q margin=5.9348 | — |
| 8 | host_discovery(server) | 8 | 0.50 | Q margin=1.8491 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=1.4939 | — |
| 10 | service_scan(server) | 8 | 0.50 | Q margin=2.6529 | — |
| 11 | subnet_discovery(db) | 2 | 0.75 | Q margin=1.0776 | — |
| 12 | service_scan(db) | 7 | 0.75 | Q margin=2.1375 | — |
| 13 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.1063 | redundant |
| 14 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.8309 | — |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.3028 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2936 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3066 | redundant |

## ASCII summary

```
Episode: ep_20261209T151422_dqn_s23  strategy=dqn  seed=23  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.08   1.00   0.00     57.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.12   1.00   0.00     27.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   4  service_scan(vpn)         +4h,+4s   0.21   1.00   0.00     57.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  service_scan(mgmt)        +4h,+4s   0.29   1.00   0.25     57.0      31
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.29   1.00   0.25     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +8h,+8s   0.46   1.00   0.25    117.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   8  host_discovery(server)       +8h   0.62   1.00   0.50     79.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.62   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)         +8s   0.62   1.00   0.50     37.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
  11  subnet_discovery(db)         +2h   0.67   1.00   0.75     18.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=2
      scan_duration_ms=0
  12  service_scan(db)          +2h,+4s,+1net   0.71   1.00   0.75     52.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  13  service_scan(mgmt)             —   0.71   1.00   0.75     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(mgmt)        +1h,+1s   0.73   1.00   0.75     12.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  15  service_scan(db)               —   0.73   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.73   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.73   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
