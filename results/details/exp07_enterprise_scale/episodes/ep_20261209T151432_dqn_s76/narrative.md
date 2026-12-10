# Episode narrative: ep_20261209T151432_dqn_s76

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 76
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=29.3874 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.6107 | — |
| 4 | service_scan(mgmt) | 8 | 0.25 | Q margin=2.1987 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=24.5505 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=3.715 | — |
| 7 | host_discovery(server) | 5 | 0.50 | Q margin=2.1903 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=3.0628 | — |
| 9 | service_scan(server) | 6 | 0.50 | Q margin=1.3753 | — |
| 10 | subnet_discovery(db) | 4 | 0.75 | Q margin=1.1284 | — |
| 11 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.7901 | redundant |
| 12 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.0584 | redundant |
| 13 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.0699 | redundant |
| 14 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.1159 | redundant |
| 15 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.2883 | redundant |
| 16 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.1979 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.8762 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2824 | redundant |
| 19 | service_scan(db) | 0 | 0.75 | Q margin=0.3115 | redundant |
| 20 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.3995 | redundant |

## ASCII summary

```
Episode: ep_20261209T151432_dqn_s76  strategy=dqn  seed=76  backend=stochastic_fixture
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
   6  service_scan(user)        +8h,+8s   0.44   1.00   0.25    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  host_discovery(server)       +5h   0.54   1.00   0.50     49.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.54   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)      +1h,+5s   0.56   1.00   0.50     32.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  subnet_discovery(db)         +4h   0.65   1.00   0.75     38.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  11  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  service_scan(db)               —   0.65   1.00   0.75     -5.0       2
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  subnet_discovery(db)           —   0.65   1.00   0.75     -4.0       0
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 20 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
