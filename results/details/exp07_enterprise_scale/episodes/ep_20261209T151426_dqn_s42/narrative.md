# Episode narrative: ep_20261209T151426_dqn_s42

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 42
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=26.9995 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=0.7588 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.8886 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=27.8735 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=5.3608 | — |
| 7 | host_discovery(server) | 6 | 0.25 | Q margin=1.8605 | — |
| 8 | host_discovery(server) | 2 | 0.50 | Q margin=0.5565 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=0.7321 | — |
| 10 | service_scan(server) | 7 | 0.50 | Q margin=4.1972 | — |
| 11 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.698 | — |
| 12 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.5345 | redundant |
| 13 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.4089 | redundant |
| 14 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.3725 | redundant |
| 15 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.338 | redundant |
| 16 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2071 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0559 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0282 | redundant |
| 19 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0018 | redundant |
| 20 | service_scan(db) | 5 | 0.75 | Q margin=0.0711 | — |
| 21 | host_discovery(db) | 0 | 0.75 | Q margin=1.2363 | redundant |

## ASCII summary

```
Episode: ep_20261209T151426_dqn_s42  strategy=dqn  seed=42  backend=stochastic_fixture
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
   6  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +6h   0.56   1.00   0.25     59.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   8  host_discovery(server)       +2h   0.60   1.00   0.50     19.0      27
      valid_actions=17
      step_outcome: Δcrit=0.25 facts=2
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.60   1.00   0.50     33.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)         +7s   0.60   1.00   0.50     32.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  11  subnet_discovery(db)         +4h   0.69   1.00   0.75     38.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  12  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      12
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      10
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
  19  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  service_scan(db)          +4s,+1net   0.69   1.00   0.75     32.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  21  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 21 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
