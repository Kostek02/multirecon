# Episode narrative: ep_20261209T151433_dqn_s78

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 78
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=3.9915 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=4.7454 | — |
| 6 | service_scan(user) | 12 | 0.00 | Q margin=2.6582 | — |
| 7 | service_scan(server) | 8 | 0.25 | Q margin=3.2263 | — |
| 8 | service_scan(server) | 8 | 0.25 | Q margin=0.0607 | — |
| 9 | pivot(host24) | 1 | 0.25 | Q margin=7.3341 | — |
| 10 | service_scan(mgmt) | 8 | 0.50 | Q margin=4.3463 | — |
| 11 | service_scan(db) | 7 | 0.75 | Q margin=1.9054 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=0.0034 | redundant |
| 13 | service_scan(db) | 2 | 0.75 | Q margin=0.1613 | — |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.2288 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.2823 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.229 | redundant |

## ASCII summary

```
Episode: ep_20261209T151433_dqn_s78  strategy=dqn  seed=78  backend=stochastic_fixture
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
   7  service_scan(server)      +4h,+4s   0.40   1.00   0.25     57.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   8  service_scan(server)      +4h,+4s   0.48   1.00   0.25     57.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.48   1.00   0.25     33.0      21
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(mgmt)        +4h,+4s   0.56   1.00   0.50     57.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
  11  service_scan(db)          +3h,+3s,+1net   0.62   1.00   0.75     57.0      15
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.62   1.00   0.75     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(db)          +1h,+1s   0.65   1.00   0.75     12.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(db)               —   0.65   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)               —   0.65   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.65   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 16 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
