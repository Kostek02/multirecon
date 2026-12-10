# Episode narrative: ep_20261209T151435_dqn_s91

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 91
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=25.0472 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.0511 | — |
| 4 | service_scan(mgmt) | 8 | 0.25 | Q margin=3.11 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=24.1725 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=2.1263 | — |
| 7 | service_scan(server) | 12 | 0.25 | Q margin=0.4195 | — |
| 8 | pivot(host24) | 1 | 0.25 | Q margin=8.8862 | — |
| 9 | subnet_discovery(db) | 3 | 0.50 | Q margin=0.9721 | — |
| 10 | service_scan(db) | 6 | 0.50 | Q margin=3.9941 | — |
| 11 | service_scan(mgmt) | 0 | 0.50 | Q margin=2.9505 | redundant |
| 12 | service_scan(mgmt) | 2 | 0.50 | Q margin=3.2667 | — |
| 13 | service_scan(vpn) | 0 | 0.50 | Q margin=1.3362 | redundant |
| 14 | service_scan(vpn) | 0 | 0.50 | Q margin=1.0778 | redundant |
| 15 | service_scan(vpn) | 0 | 0.50 | Q margin=0.7507 | redundant |
| 16 | service_scan(vpn) | 0 | 0.50 | Q margin=0.1599 | redundant |
| 17 | host_discovery(db) | 0 | 0.50 | Q margin=1.2893 | redundant |

## ASCII summary

```
Episode: ep_20261209T151435_dqn_s91  strategy=dqn  seed=91  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +4h,+4s   0.27   1.00   0.25     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.40   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  service_scan(server)      +6h,+6s   0.52   1.00   0.25     87.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.52   1.00   0.25     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  subnet_discovery(db)         +3h   0.58   1.00   0.50     28.0      22
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  10  service_scan(db)          +1h,+4s,+1net   0.60   1.00   0.50     42.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  service_scan(mgmt)             —   0.60   1.00   0.50     -5.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.62   1.00   0.50     12.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.62   1.00   0.50     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.62   1.00   0.50     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.62   1.00   0.50     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.62   1.00   0.50     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  host_discovery(db)             —   0.62   1.00   0.50     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
