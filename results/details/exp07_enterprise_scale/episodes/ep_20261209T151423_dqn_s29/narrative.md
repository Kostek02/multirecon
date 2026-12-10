# Episode narrative: ep_20261209T151423_dqn_s29

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 29
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=3.7464 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=22.9657 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=5.9012 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=2.2284 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=4.6854 | — |
| 9 | service_scan(server) | 7 | 0.50 | Q margin=5.9633 | — |
| 10 | service_scan(db) | 4 | 0.50 | Q margin=0.6914 | — |
| 11 | service_scan(mgmt) | 0 | 0.50 | Q margin=2.251 | redundant |
| 12 | service_scan(mgmt) | 0 | 0.50 | Q margin=1.7997 | redundant |
| 13 | service_scan(mgmt) | 0 | 0.50 | Q margin=1.2175 | redundant |
| 14 | service_scan(mgmt) | 0 | 0.50 | Q margin=0.7858 | redundant |
| 15 | service_scan(mgmt) | 0 | 0.50 | Q margin=0.0448 | redundant |
| 16 | service_scan(db) | 5 | 0.75 | Q margin=0.4825 | — |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.461 | redundant |

## ASCII summary

```
Episode: ep_20261209T151423_dqn_s29  strategy=dqn  seed=29  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +6h,+6s   0.12   1.00   0.00     87.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.12   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(vpn)         +3h,+3s   0.19   1.00   0.00     42.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(mgmt)        +5h,+5s   0.29   1.00   0.25     72.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.29   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +8h,+8s   0.46   1.00   0.25    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.60   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.60   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)         +7s   0.60   1.00   0.50     32.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  10  service_scan(db)          +2h,+2s   0.65   1.00   0.50     27.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  11  service_scan(mgmt)             —   0.65   1.00   0.50     -5.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(mgmt)             —   0.65   1.00   0.50     -5.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(mgmt)             —   0.65   1.00   0.50     -5.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(mgmt)             —   0.65   1.00   0.50     -5.0       8
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(mgmt)             —   0.65   1.00   0.50     -5.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)          +2h,+2s,+1net   0.69   1.00   0.75     42.0       2
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
