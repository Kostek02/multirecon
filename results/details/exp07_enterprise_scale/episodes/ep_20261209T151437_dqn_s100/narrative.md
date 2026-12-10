# Episode narrative: ep_20261209T151437_dqn_s100

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 100
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 4 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=3.818 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=19.5678 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=6.0927 | — |
| 7 | service_scan(server) | 12 | 0.50 | Q margin=0.6917 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=1.6112 | — |
| 9 | service_scan(user) | 4 | 0.50 | Q margin=2.2538 | — |
| 10 | service_scan(db) | 9 | 0.75 | Q margin=2.2542 | — |
| 11 | service_scan(vpn) | 2 | 0.75 | Q margin=2.1117 | — |
| 12 | service_scan(vpn) | 2 | 0.75 | Q margin=2.548 | — |
| 13 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.1695 | redundant |
| 14 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.2274 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.1898 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3229 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.0125 | redundant |

## ASCII summary

```
Episode: ep_20261209T151437_dqn_s100  strategy=dqn  seed=100  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +5h,+5s   0.27   1.00   0.25     72.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.40   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  service_scan(server)      +6h,+6s   0.52   1.00   0.50     87.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=12
      scan_duration_ms=1
   8  pivot(host24)              +1net   0.52   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(user)        +2h,+2s   0.56   1.00   0.50     27.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(db)          +4h,+4s,+1net   0.65   1.00   0.75     72.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(vpn)         +1h,+1s   0.67   1.00   0.75     12.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  service_scan(vpn)         +1h,+1s   0.69   1.00   0.75     12.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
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
