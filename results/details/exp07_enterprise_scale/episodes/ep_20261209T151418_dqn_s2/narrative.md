# Episode narrative: ep_20261209T151418_dqn_s2

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 2
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=29.3874 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.6107 | — |
| 4 | service_scan(mgmt) | 6 | 0.00 | Q margin=2.1987 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=18.7696 | — |
| 6 | service_scan(user) | 14 | 0.00 | Q margin=6.0707 | — |
| 7 | service_scan(server) | 10 | 0.25 | Q margin=0.0909 | — |
| 8 | host_discovery(server) | 2 | 0.25 | Q margin=1.9195 | — |
| 9 | subnet_discovery(server) | 1 | 0.25 | Q margin=0.1407 | — |
| 10 | pivot(host24) | 1 | 0.25 | Q margin=2.5385 | — |
| 11 | host_discovery(db) | 3 | 0.50 | Q margin=0.9824 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.8184 | — |
| 13 | service_scan(db) | 4 | 0.75 | Q margin=0.1958 | — |
| 14 | service_scan(mgmt) | 2 | 0.75 | Q margin=1.0129 | — |
| 15 | service_scan(db) | 2 | 0.75 | Q margin=0.1537 | — |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=2.3845 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=1.4047 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.8588 | redundant |

## ASCII summary

```
Episode: ep_20261209T151418_dqn_s2  strategy=dqn  seed=2  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +3h,+3s   0.25   1.00   0.00     42.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.40   1.00   0.00    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  service_scan(server)      +5h,+5s   0.50   1.00   0.25     72.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   8  host_discovery(server)       +2h   0.54   1.00   0.25     19.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   9  subnet_discovery(server)     +1h   0.56   1.00   0.25      8.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.56   1.00   0.25     33.0      21
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(db)           +3h   0.62   1.00   0.50     29.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.65   1.00   0.75     12.0      17
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=2
      scan_duration_ms=0
  13  service_scan(db)          +3s,+1net   0.65   1.00   0.75     27.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  14  service_scan(mgmt)        +1h,+1s   0.67   1.00   0.75     12.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  15  service_scan(db)          +1h,+1s   0.69   1.00   0.75     12.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
