# Episode narrative: ep_20261209T151419_dqn_s9

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 9
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=23.262 | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.531 | — |
| 4 | service_scan(vpn) | 6 | 0.25 | Q margin=2.2101 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=18.8083 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=6.0417 | — |
| 7 | host_discovery(server) | 6 | 0.50 | Q margin=1.5686 | — |
| 8 | service_scan(server) | 8 | 0.50 | Q margin=1.5628 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=2.146 | — |
| 10 | subnet_discovery(db) | 0 | 0.50 | Q margin=0.2248 | redundant |
| 11 | subnet_discovery(db) | 3 | 0.75 | Q margin=0.0925 | — |
| 12 | service_scan(db) | 5 | 0.75 | Q margin=0.0051 | — |
| 13 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.7781 | redundant |
| 14 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.9684 | redundant |
| 15 | service_scan(mgmt) | 0 | 0.75 | Q margin=2.0866 | redundant |
| 16 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.9291 | redundant |
| 17 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.5467 | redundant |
| 18 | host_discovery(db) | 0 | 0.75 | Q margin=1.0566 | redundant |

## ASCII summary

```
Episode: ep_20261209T151419_dqn_s9  strategy=dqn  seed=9  backend=stochastic_fixture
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
   4  service_scan(vpn)         +3h,+3s   0.25   1.00   0.25     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +8h,+8s   0.42   1.00   0.25    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  host_discovery(server)       +6h   0.54   1.00   0.50     59.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   8  service_scan(server)      +1h,+7s   0.56   1.00   0.50     42.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.56   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  subnet_discovery(db)           —   0.56   1.00   0.50     -4.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  subnet_discovery(db)         +3h   0.62   1.00   0.75     28.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  12  service_scan(db)          +1h,+3s,+1net   0.65   1.00   0.75     37.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  13  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(mgmt)             —   0.65   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)             —   0.65   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
