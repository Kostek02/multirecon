# Episode narrative: ep_20261209T151418_dqn_s4

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 4
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=26.9995 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=0.7588 | — |
| 4 | service_scan(mgmt) | 8 | 0.00 | Q margin=2.8886 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=28.7788 | — |
| 6 | service_scan(user) | 12 | 0.00 | Q margin=5.4499 | — |
| 7 | host_discovery(server) | 4 | 0.00 | Q margin=1.8166 | — |
| 8 | service_scan(server) | 12 | 0.25 | Q margin=1.3014 | — |
| 9 | pivot(host24) | 1 | 0.25 | Q margin=5.7871 | — |
| 10 | subnet_discovery(db) | 3 | 0.50 | Q margin=1.1474 | — |
| 11 | service_scan(db) | 6 | 0.50 | Q margin=1.8765 | — |
| 12 | service_scan(vpn) | 0 | 0.50 | Q margin=1.9629 | redundant |
| 13 | service_scan(vpn) | 0 | 0.50 | Q margin=1.9667 | redundant |
| 14 | service_scan(vpn) | 0 | 0.50 | Q margin=1.9674 | redundant |
| 15 | service_scan(vpn) | 0 | 0.50 | Q margin=1.3218 | redundant |
| 16 | service_scan(vpn) | 0 | 0.50 | Q margin=0.6294 | redundant |
| 17 | service_scan(db) | 0 | 0.50 | Q margin=0.2918 | redundant |

## ASCII summary

```
Episode: ep_20261209T151418_dqn_s4  strategy=dqn  seed=4  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +4h,+4s   0.27   1.00   0.00     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.40   1.00   0.00     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +4h   0.48   1.00   0.00     39.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   8  service_scan(server)      +4h,+8s   0.56   1.00   0.25     77.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=12
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.56   1.00   0.25     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  subnet_discovery(db)         +3h   0.62   1.00   0.50     28.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  11  service_scan(db)          +1h,+4s,+1net   0.65   1.00   0.50     42.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.65   1.00   0.50     -5.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.65   1.00   0.50     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.65   1.00   0.50     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.65   1.00   0.50     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.65   1.00   0.50     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.65   1.00   0.50     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
