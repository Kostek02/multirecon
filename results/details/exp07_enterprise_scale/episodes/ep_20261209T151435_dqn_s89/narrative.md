# Episode narrative: ep_20261209T151435_dqn_s89

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 89
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=4.9673 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=4.7454 | — |
| 6 | service_scan(user) | 12 | 0.00 | Q margin=2.6582 | — |
| 7 | service_scan(server) | 16 | 0.25 | Q margin=2.3023 | — |
| 8 | pivot(host24) | 1 | 0.25 | Q margin=8.1034 | — |
| 9 | service_scan(mgmt) | 4 | 0.50 | Q margin=3.5593 | — |
| 10 | service_scan(db) | 9 | 0.75 | Q margin=0.9198 | — |
| 11 | host_discovery(mgmt) | 3 | 0.75 | Q margin=0.0902 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=1.3155 | redundant |
| 13 | service_scan(vpn) | 2 | 0.75 | Q margin=0.9735 | — |
| 14 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.5988 | — |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.2468 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2344 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2981 | redundant |

## ASCII summary

```
Episode: ep_20261209T151435_dqn_s89  strategy=dqn  seed=89  backend=stochastic_fixture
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
   4  service_scan(vpn)         +3h,+3s   0.19   1.00   0.00     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.19   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.31   1.00   0.00     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  service_scan(server)      +8h,+8s   0.48   1.00   0.25    117.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=16
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.48   1.00   0.25     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(mgmt)        +2h,+2s   0.52   1.00   0.50     27.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  10  service_scan(db)          +4h,+4s,+1net   0.60   1.00   0.75     72.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  host_discovery(mgmt)         +3h   0.67   1.00   0.75     29.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)         +1h,+1s   0.69   1.00   0.75     12.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(mgmt)           +2s   0.69   1.00   0.75      7.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  15  service_scan(db)               —   0.69   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
