# Episode narrative: ep_20261209T151428_dqn_s52

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 52
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=19.697 | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | Q margin=0.7334 | — |
| 4 | host_discovery(vpn) | 0 | 0.25 | Q margin=1.0336 | redundant |
| 5 | host_discovery(vpn) | 4 | 0.25 | Q margin=1.0336 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=18.1771 | — |
| 7 | service_scan(user) | 8 | 0.25 | Q margin=5.0506 | — |
| 8 | service_scan(server) | 16 | 0.50 | Q margin=4.2521 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=2.3234 | — |
| 10 | service_scan(user) | 8 | 0.50 | Q margin=1.864 | — |
| 11 | service_scan(db) | 7 | 0.75 | Q margin=2.3234 | — |
| 12 | service_scan(vpn) | 3 | 0.75 | Q margin=0.6167 | — |
| 13 | subnet_discovery(db) | 1 | 0.75 | Q margin=0.1908 | — |
| 14 | service_scan(db) | 1 | 0.75 | Q margin=0.7165 | — |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.7566 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.5958 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.4793 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.4362 | redundant |

## ASCII summary

```
Episode: ep_20261209T151428_dqn_s52  strategy=dqn  seed=52  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.08   1.00   0.00     57.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.08   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(mgmt)        +5h,+5s   0.19   1.00   0.25     72.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   4  host_discovery(vpn)            —   0.19   1.00   0.25     -3.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  host_discovery(vpn)          +4h   0.27   1.00   0.25     39.0      35
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.27   1.00   0.25     68.0      33
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +4h,+4s   0.35   1.00   0.25     57.0      30
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(server)      +8h,+8s   0.52   1.00   0.50    117.0      27
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=16
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.52   1.00   0.50     33.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(user)        +4h,+4s   0.60   1.00   0.50     57.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
  11  service_scan(db)          +3h,+3s,+1net   0.67   1.00   0.75     57.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  12  service_scan(vpn)            +3s   0.67   1.00   0.75     12.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  13  subnet_discovery(db)         +1h   0.69   1.00   0.75      8.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  14  service_scan(db)             +1s   0.69   1.00   0.75      2.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  15  service_scan(db)               —   0.69   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
