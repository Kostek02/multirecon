# Episode narrative: ep_20261209T151423_dqn_s26

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 26
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 4 | 0.00 | Q margin=2.3988 | — |
| 4 | pivot(host07) | 2 | 0.00 | Q margin=5.3288 | — |
| 5 | service_scan(user) | 10 | 0.00 | Q margin=6.1143 | — |
| 6 | service_scan(mgmt) | 8 | 0.25 | Q margin=3.7221 | — |
| 7 | service_scan(user) | 4 | 0.25 | Q margin=1.5223 | — |
| 8 | service_scan(server) | 16 | 0.50 | Q margin=0.6394 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=5.2736 | — |
| 10 | service_scan(db) | 6 | 0.50 | Q margin=2.2542 | — |
| 11 | service_scan(vpn) | 4 | 0.50 | Q margin=2.3757 | — |
| 12 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.1178 | redundant |
| 13 | subnet_discovery(mgmt) | 1 | 0.50 | Q margin=0.1178 | — |
| 14 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.0429 | redundant |
| 15 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.0046 | redundant |
| 16 | service_scan(mgmt) | 1 | 0.50 | Q margin=0.0657 | — |
| 17 | service_scan(db) | 0 | 0.50 | Q margin=0.3182 | redundant |
| 18 | host_discovery(db) | 1 | 0.75 | Q margin=0.7466 | — |

## ASCII summary

```
Episode: ep_20261209T151423_dqn_s26  strategy=dqn  seed=26  backend=stochastic_fixture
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
   5  service_scan(user)        +5h,+5s   0.27   1.00   0.00     72.0      32
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   6  service_scan(mgmt)        +4h,+4s   0.35   1.00   0.25     57.0      29
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   7  service_scan(user)        +2h,+2s   0.40   1.00   0.25     27.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   8  service_scan(server)      +8h,+8s   0.56   1.00   0.50    117.0      23
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=16
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.56   1.00   0.50     33.0      21
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(db)          +3h,+3s   0.62   1.00   0.50     42.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  service_scan(vpn)         +2h,+2s   0.67   1.00   0.50     27.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  12  subnet_discovery(mgmt)         —   0.67   1.00   0.50     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(mgmt)       +1h   0.69   1.00   0.50      8.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  14  subnet_discovery(mgmt)         —   0.69   1.00   0.50     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(mgmt)         —   0.69   1.00   0.50     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(mgmt)           +1s   0.69   1.00   0.50      2.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.50     -5.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)           +1h   0.71   1.00   0.75      9.0       0
      valid_actions=7
      step_outcome: Δcrit=0.25 facts=1
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
