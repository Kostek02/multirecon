# Episode narrative: ep_20261209T151429_dqn_s55

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 55
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=29.3874 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=1.6107 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=3.0269 | — |
| 5 | host_discovery(vpn) | 1 | 0.25 | Q margin=0.2708 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=21.4824 | — |
| 7 | service_scan(user) | 14 | 0.25 | Q margin=5.4865 | — |
| 8 | host_discovery(server) | 8 | 0.50 | Q margin=2.2827 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=1.4728 | — |
| 10 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.3341 | redundant |
| 11 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.1986 | redundant |
| 12 | service_scan(server) | 7 | 0.50 | Q margin=0.0674 | — |
| 13 | host_discovery(db) | 4 | 0.75 | Q margin=1.751 | — |
| 14 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.0356 | redundant |
| 15 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.1783 | redundant |
| 16 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.3248 | redundant |
| 17 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.0406 | redundant |
| 18 | service_scan(vpn) | 0 | 0.75 | Q margin=0.2831 | redundant |
| 19 | service_scan(vpn) | 1 | 0.75 | Q margin=0.1338 | — |
| 20 | service_scan(db) | 4 | 0.75 | Q margin=0.1532 | — |
| 21 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.4469 | redundant |

## ASCII summary

```
Episode: ep_20261209T151429_dqn_s55  strategy=dqn  seed=55  backend=stochastic_fixture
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
   3  service_scan(vpn)         +3h,+3s   0.17   1.00   0.00     42.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(mgmt)        +5h,+5s   0.27   1.00   0.25     72.0      34
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  host_discovery(vpn)          +1h   0.29   1.00   0.25      9.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.29   1.00   0.25     68.0      31
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   8  host_discovery(server)       +8h   0.60   1.00   0.50     79.0      27
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.60   1.00   0.50     33.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  host_discovery(mgmt)           —   0.60   1.00   0.50     -3.0      24
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(mgmt)           —   0.60   1.00   0.50     -3.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(server)         +7s   0.60   1.00   0.50     32.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  13  host_discovery(db)           +4h   0.69   1.00   0.75     39.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  14  subnet_discovery(mgmt)         —   0.69   1.00   0.75     -4.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       8
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  service_scan(vpn)            +1s   0.69   1.00   0.75      2.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  20  service_scan(db)          +3s,+1net   0.69   1.00   0.75     27.0       2
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  21  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 21 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
