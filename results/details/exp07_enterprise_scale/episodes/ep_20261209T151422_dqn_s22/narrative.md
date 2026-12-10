# Episode narrative: ep_20261209T151422_dqn_s22

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=1.0303 | — |
| 4 | pivot(host07) | 2 | 0.00 | Q margin=2.1171 | — |
| 5 | service_scan(mgmt) | 6 | 0.00 | Q margin=0.6331 | — |
| 6 | service_scan(user) | 12 | 0.00 | Q margin=4.9202 | — |
| 7 | host_discovery(server) | 7 | 0.25 | Q margin=0.5406 | — |
| 8 | service_scan(server) | 7 | 0.25 | Q margin=1.8843 | — |
| 9 | pivot(host24) | 1 | 0.25 | Q margin=8.1267 | — |
| 10 | service_scan(db) | 9 | 0.50 | Q margin=0.8738 | — |
| 11 | service_scan(mgmt) | 2 | 0.50 | Q margin=7.4896 | — |
| 12 | service_scan(vpn) | 2 | 0.50 | Q margin=3.925 | — |
| 13 | service_scan(mgmt) | 2 | 0.75 | Q margin=1.2497 | — |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.1699 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=0.677 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=0.2461 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.3086 | redundant |

## ASCII summary

```
Episode: ep_20261209T151422_dqn_s22  strategy=dqn  seed=22  backend=stochastic_fixture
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
   3  service_scan(vpn)         +3h,+3s   0.17   1.00   0.00     42.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  pivot(host07)              +2net   0.17   1.00   0.00     68.0      35
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   5  service_scan(mgmt)        +3h,+3s   0.23   1.00   0.00     42.0      32
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   6  service_scan(user)        +6h,+6s   0.35   1.00   0.00     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.50   1.00   0.25     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  service_scan(server)      +1h,+6s   0.52   1.00   0.25     37.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.52   1.00   0.25     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(db)          +4h,+4s,+1net   0.60   1.00   0.50     72.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(mgmt)        +1h,+1s   0.62   1.00   0.50     12.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  service_scan(vpn)         +1h,+1s   0.65   1.00   0.50     12.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(mgmt)        +1h,+1s   0.67   1.00   0.75     12.0      11
      valid_actions=22
      step_outcome: Δcrit=0.25 facts=2
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
