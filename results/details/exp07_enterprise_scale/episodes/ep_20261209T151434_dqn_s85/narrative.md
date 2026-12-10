# Episode narrative: ep_20261209T151434_dqn_s85

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 85
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.0303 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.2338 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=29.2873 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=4.7663 | — |
| 7 | host_discovery(server) | 6 | 0.50 | Q margin=1.3211 | — |
| 8 | service_scan(server) | 9 | 0.50 | Q margin=0.8002 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=4.8671 | — |
| 10 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.1899 | — |
| 11 | service_scan(db) | 2 | 0.75 | Q margin=1.5286 | — |
| 12 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2719 | redundant |
| 13 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.5052 | redundant |
| 14 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.7099 | redundant |
| 15 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.7726 | redundant |
| 16 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.5423 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.4262 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2407 | redundant |
| 19 | service_scan(db) | 1 | 0.75 | Q margin=0.1292 | — |
| 20 | host_discovery(db) | 0 | 0.75 | Q margin=1.0499 | redundant |

## ASCII summary

```
Episode: ep_20261209T151434_dqn_s85  strategy=dqn  seed=85  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +5h,+5s   0.29   1.00   0.25     72.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.29   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.42   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +6h   0.54   1.00   0.50     59.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   8  service_scan(server)      +2h,+7s   0.58   1.00   0.50     52.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.58   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  subnet_discovery(db)         +4h   0.67   1.00   0.75     38.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  11  service_scan(db)             +2s   0.67   1.00   0.75      7.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0      12
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0       8
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0       6
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.67   1.00   0.75     -4.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  service_scan(db)             +1s   0.67   1.00   0.75      2.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  20  host_discovery(db)             —   0.67   1.00   0.75     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 20 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
