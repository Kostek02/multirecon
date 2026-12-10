# Episode narrative: ep_20261209T151423_dqn_s28

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 28
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 4 | 0.00 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=18.7168 | — |
| 6 | service_scan(user) | 16 | 0.00 | Q margin=4.8542 | — |
| 7 | service_scan(server) | 14 | 0.25 | Q margin=2.4291 | — |
| 8 | service_scan(mgmt) | 4 | 0.50 | Q margin=1.4469 | — |
| 9 | service_scan(server) | 2 | 0.50 | Q margin=2.5534 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=14.9302 | — |
| 11 | service_scan(db) | 7 | 0.75 | Q margin=1.9054 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.1595 | — |
| 13 | service_scan(db) | 2 | 0.75 | Q margin=0.2943 | — |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.2976 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.3139 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3066 | redundant |

## ASCII summary

```
Episode: ep_20261209T151423_dqn_s28  strategy=dqn  seed=28  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +2h,+2s   0.25   1.00   0.00     27.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +8h,+8s   0.42   1.00   0.00    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  service_scan(server)      +7h,+7s   0.56   1.00   0.25    102.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=14
      scan_duration_ms=0
   8  service_scan(mgmt)        +2h,+2s   0.60   1.00   0.50     27.0      23
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
   9  service_scan(server)      +1h,+1s   0.62   1.00   0.50     12.0      20
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.62   1.00   0.50     33.0      18
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(db)          +3h,+3s,+1net   0.69   1.00   0.75     57.0      15
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.71   1.00   0.75     12.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(db)          +1h,+1s   0.73   1.00   0.75     12.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(db)               —   0.73   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)               —   0.73   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.73   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 16 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
