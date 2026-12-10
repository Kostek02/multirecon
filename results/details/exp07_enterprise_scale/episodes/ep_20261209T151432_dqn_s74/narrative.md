# Episode narrative: ep_20261209T151432_dqn_s74

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 74
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=20.7117 | — |
| 3 | service_scan(mgmt) | 8 | 0.25 | Q margin=3.096 | — |
| 4 | service_scan(vpn) | 6 | 0.25 | Q margin=2.6667 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=15.6883 | — |
| 6 | service_scan(user) | 8 | 0.25 | Q margin=5.0899 | — |
| 7 | service_scan(user) | 8 | 0.25 | Q margin=0.8243 | — |
| 8 | service_scan(server) | 14 | 0.50 | Q margin=0.1146 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=4.4462 | — |
| 10 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.9934 | — |
| 11 | service_scan(db) | 5 | 0.75 | Q margin=0.8969 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=4.7965 | — |
| 13 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.9946 | redundant |
| 14 | service_scan(mgmt) | 0 | 0.75 | Q margin=2.1163 | redundant |
| 15 | service_scan(mgmt) | 0 | 0.75 | Q margin=2.2346 | redundant |
| 16 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.5225 | redundant |
| 17 | host_discovery(db) | 0 | 0.75 | Q margin=0.3282 | redundant |

## ASCII summary

```
Episode: ep_20261209T151432_dqn_s74  strategy=dqn  seed=74  backend=stochastic_fixture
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
   4  service_scan(vpn)         +3h,+3s   0.23   1.00   0.25     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.23   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +4h,+4s   0.31   1.00   0.25     57.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   7  service_scan(user)        +4h,+4s   0.40   1.00   0.25     57.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(server)      +7h,+7s   0.54   1.00   0.50    102.0      23
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=14
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.54   1.00   0.50     33.0      21
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  subnet_discovery(db)         +4h   0.62   1.00   0.75     38.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  11  service_scan(db)          +4s,+1net   0.62   1.00   0.75     32.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.65   1.00   0.75     12.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  host_discovery(db)             —   0.65   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
