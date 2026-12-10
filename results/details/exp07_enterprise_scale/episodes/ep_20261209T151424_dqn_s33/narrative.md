# Episode narrative: ep_20261209T151424_dqn_s33

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 33
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=20.7117 | — |
| 3 | service_scan(mgmt) | 8 | 0.25 | Q margin=3.096 | — |
| 4 | service_scan(vpn) | 8 | 0.25 | Q margin=3.2172 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=22.09 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=1.1422 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=1.4302 | — |
| 8 | service_scan(server) | 8 | 0.50 | Q margin=1.6766 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=10.9878 | — |
| 10 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.552 | — |
| 11 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.1908 | redundant |
| 12 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.3101 | redundant |
| 13 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.3292 | redundant |
| 14 | subnet_discovery(db) | 0 | 0.75 | Q margin=1.2232 | redundant |
| 15 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.971 | redundant |
| 16 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.7122 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.3395 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0484 | redundant |
| 19 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0059 | redundant |
| 20 | service_scan(db) | 4 | 0.75 | Q margin=0.0885 | — |

## ASCII summary

```
Episode: ep_20261209T151424_dqn_s33  strategy=dqn  seed=33  backend=stochastic_fixture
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
   3  service_scan(mgmt)        +4h,+4s   0.17   1.00   0.25     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   4  service_scan(vpn)         +4h,+4s   0.25   1.00   0.25     57.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.38   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.52   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  service_scan(server)      +1h,+7s   0.54   1.00   0.50     42.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.54   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  subnet_discovery(db)         +4h   0.62   1.00   0.75     38.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  11  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  subnet_discovery(db)           —   0.62   1.00   0.75     -4.0       3
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  service_scan(db)          +3s,+1net   0.62   1.00   0.75     27.0       0
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0

Finished: 20 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
