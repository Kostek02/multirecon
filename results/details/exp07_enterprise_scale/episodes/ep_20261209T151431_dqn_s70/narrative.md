# Episode narrative: ep_20261209T151431_dqn_s70

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 70
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=25.0472 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.0511 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=3.11 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=27.2959 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=5.9344 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=1.8333 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=5.2231 | — |
| 9 | service_scan(server) | 6 | 0.50 | Q margin=1.0776 | — |
| 10 | subnet_discovery(db) | 3 | 0.50 | Q margin=0.3393 | — |
| 11 | service_scan(db) | 5 | 0.75 | Q margin=2.7852 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=2.0442 | redundant |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=2.2241 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.8848 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=0.65 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2778 | redundant |
| 17 | service_scan(db) | 1 | 0.75 | Q margin=0.2291 | — |

## ASCII summary

```
Episode: ep_20261209T151431_dqn_s70  strategy=dqn  seed=70  backend=stochastic_fixture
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
   6  service_scan(user)        +6h,+6s   0.42   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.56   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.56   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)      +1h,+5s   0.58   1.00   0.50     32.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  subnet_discovery(db)         +3h   0.65   1.00   0.50     28.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  11  service_scan(db)          +1h,+3s,+1net   0.67   1.00   0.75     37.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.67   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)             +1s   0.67   1.00   0.75      2.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
