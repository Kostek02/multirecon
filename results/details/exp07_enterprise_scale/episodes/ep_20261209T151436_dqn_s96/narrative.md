# Episode narrative: ep_20261209T151436_dqn_s96

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=29.3874 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.6107 | — |
| 4 | service_scan(mgmt) | 8 | 0.25 | Q margin=2.1987 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=20.9119 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=5.532 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=0.2092 | — |
| 8 | service_scan(server) | 6 | 0.50 | Q margin=1.4022 | — |
| 9 | host_discovery(server) | 0 | 0.50 | Q margin=1.4463 | redundant |
| 10 | host_discovery(server) | 0 | 0.50 | Q margin=1.1686 | redundant |
| 11 | host_discovery(server) | 1 | 0.50 | Q margin=0.9373 | — |
| 12 | pivot(host24) | 1 | 0.50 | Q margin=5.805 | — |
| 13 | subnet_discovery(db) | 3 | 0.50 | Q margin=1.0775 | — |
| 14 | subnet_discovery(db) | 1 | 0.75 | Q margin=0.192 | — |
| 15 | service_scan(mgmt) | 2 | 0.75 | Q margin=2.2926 | — |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=0.664 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0784 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0271 | redundant |
| 19 | service_scan(db) | 1 | 0.75 | Q margin=0.1531 | — |
| 20 | service_scan(db) | 4 | 0.75 | Q margin=0.3066 | — |

## ASCII summary

```
Episode: ep_20261209T151436_dqn_s96  strategy=dqn  seed=96  backend=stochastic_fixture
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
   6  service_scan(user)        +7h,+7s   0.42   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.56   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  service_scan(server)         +6s   0.56   1.00   0.50     27.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  host_discovery(server)         —   0.56   1.00   0.50     -3.0      24
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(server)         —   0.56   1.00   0.50     -3.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(server)       +1h   0.58   1.00   0.50      9.0      22
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  12  pivot(host24)              +1net   0.58   1.00   0.50     33.0      20
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  13  subnet_discovery(db)         +3h   0.65   1.00   0.50     28.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  14  subnet_discovery(db)         +1h   0.67   1.00   0.75      8.0      16
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=1
      scan_duration_ms=0
  15  service_scan(mgmt)        +1h,+1s   0.69   1.00   0.75     12.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       8
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       6
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  service_scan(db)             +1s   0.69   1.00   0.75      2.0       3
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  20  service_scan(db)          +3s,+1net   0.69   1.00   0.75     27.0       0
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0

Finished: 20 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
