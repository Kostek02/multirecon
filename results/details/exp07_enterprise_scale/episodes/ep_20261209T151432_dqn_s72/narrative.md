# Episode narrative: ep_20261209T151432_dqn_s72

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 72
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=3.9915 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.3844 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=30.5759 | — |
| 7 | service_scan(user) | 10 | 0.25 | Q margin=4.7662 | — |
| 8 | host_discovery(server) | 6 | 0.50 | Q margin=2.152 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=0.7046 | — |
| 10 | service_scan(user) | 2 | 0.50 | Q margin=0.5623 | — |
| 11 | service_scan(user) | 4 | 0.50 | Q margin=5.8067 | — |
| 12 | service_scan(server) | 10 | 0.50 | Q margin=1.3464 | — |
| 13 | service_scan(db) | 9 | 0.75 | Q margin=2.1751 | — |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.1619 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.1958 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.1561 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.3047 | redundant |

## ASCII summary

```
Episode: ep_20261209T151432_dqn_s72  strategy=dqn  seed=72  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.10   1.00   0.00     72.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.12   1.00   0.00     12.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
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
   7  service_scan(user)        +5h,+5s   0.40   1.00   0.25     72.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   8  host_discovery(server)       +6h   0.52   1.00   0.50     59.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.52   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(user)        +1h,+1s   0.54   1.00   0.50     12.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  service_scan(user)        +2h,+2s   0.58   1.00   0.50     27.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  12  service_scan(server)      +2h,+8s   0.62   1.00   0.50     57.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
  13  service_scan(db)          +4h,+4s,+1net   0.71   1.00   0.75     72.0      11
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  14  service_scan(db)               —   0.71   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)               —   0.71   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.71   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.71   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
