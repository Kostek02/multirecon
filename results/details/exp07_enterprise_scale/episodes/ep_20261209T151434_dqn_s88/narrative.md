# Episode narrative: ep_20261209T151434_dqn_s88

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 88
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=5.5869 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 4 | 0.00 | Q margin=2.3988 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=0.7529 | — |
| 6 | service_scan(user) | 8 | 0.00 | Q margin=4.8053 | — |
| 7 | service_scan(mgmt) | 10 | 0.25 | Q margin=0.4765 | — |
| 8 | service_scan(server) | 12 | 0.50 | Q margin=2.8114 | — |
| 9 | service_scan(server) | 4 | 0.50 | Q margin=0.8496 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=13.146 | — |
| 11 | service_scan(user) | 6 | 0.50 | Q margin=0.5697 | — |
| 12 | service_scan(db) | 9 | 0.75 | Q margin=2.2575 | — |
| 13 | service_scan(vpn) | 4 | 0.75 | Q margin=1.4809 | — |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.2537 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.2941 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3175 | redundant |

## ASCII summary

```
Episode: ep_20261209T151434_dqn_s88  strategy=dqn  seed=88  backend=stochastic_fixture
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
   4  service_scan(vpn)         +2h,+2s   0.17   1.00   0.00     27.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.17   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +4h,+4s   0.25   1.00   0.00     57.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   7  service_scan(mgmt)        +5h,+5s   0.35   1.00   0.25     72.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   8  service_scan(server)      +6h,+6s   0.48   1.00   0.50     87.0      23
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=12
      scan_duration_ms=0
   9  service_scan(server)      +2h,+2s   0.52   1.00   0.50     27.0      20
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.52   1.00   0.50     33.0      18
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(user)        +3h,+3s   0.58   1.00   0.50     42.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  12  service_scan(db)          +4h,+4s,+1net   0.67   1.00   0.75     72.0      12
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  13  service_scan(vpn)         +2h,+2s   0.71   1.00   0.75     27.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  14  service_scan(db)               —   0.71   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)               —   0.71   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.71   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 16 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
