# Episode narrative: ep_20261209T151424_dqn_s30

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 30
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 4 | 0.00 | Q margin=2.3988 | — |
| 4 | pivot(host07) | 2 | 0.00 | Q margin=5.3288 | — |
| 5 | service_scan(user) | 12 | 0.00 | Q margin=6.1143 | — |
| 6 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.3397 | — |
| 7 | service_scan(server) | 14 | 0.50 | Q margin=0.0478 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=8.8406 | — |
| 9 | service_scan(vpn) | 4 | 0.50 | Q margin=1.2391 | — |
| 10 | service_scan(db) | 4 | 0.50 | Q margin=0.9345 | — |
| 11 | service_scan(db) | 5 | 0.75 | Q margin=1.068 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=1.1612 | — |
| 13 | service_scan(user) | 4 | 0.75 | Q margin=0.2779 | — |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.3168 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.3168 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3075 | redundant |

## ASCII summary

```
Episode: ep_20261209T151424_dqn_s30  strategy=dqn  seed=30  backend=stochastic_fixture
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
   3  service_scan(vpn)         +2h,+2s   0.17   1.00   0.00     27.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   4  pivot(host07)              +2net   0.17   1.00   0.00     68.0      35
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   5  service_scan(user)        +6h,+6s   0.29   1.00   0.00     87.0      32
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   6  service_scan(mgmt)        +4h,+4s   0.38   1.00   0.25     57.0      29
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   7  service_scan(server)      +7h,+7s   0.52   1.00   0.50    102.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=14
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.52   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(vpn)         +2h,+2s   0.56   1.00   0.50     27.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(db)          +2h,+2s   0.60   1.00   0.50     27.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  11  service_scan(db)          +2h,+2s,+1net   0.65   1.00   0.75     42.0      15
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.67   1.00   0.75     12.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(user)        +2h,+2s   0.71   1.00   0.75     27.0       9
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
