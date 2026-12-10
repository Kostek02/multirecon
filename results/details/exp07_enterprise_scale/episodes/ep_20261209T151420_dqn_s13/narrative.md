# Episode narrative: ep_20261209T151420_dqn_s13

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 13
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=25.5617 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=4.8689 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=1.7247 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=0.5331 | — |
| 9 | service_scan(server) | 9 | 0.50 | Q margin=2.3626 | — |
| 10 | service_scan(db) | 9 | 0.75 | Q margin=1.0054 | — |
| 11 | service_scan(mgmt) | 2 | 0.75 | Q margin=3.6997 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=0.2509 | redundant |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=0.4171 | redundant |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.2236 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.3252 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3054 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.6135 | redundant |

## ASCII summary

```
Episode: ep_20261209T151420_dqn_s13  strategy=dqn  seed=13  backend=stochastic_fixture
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
   3  service_scan(vpn)         +4h,+4s   0.21   1.00   0.00     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  service_scan(mgmt)        +4h,+4s   0.29   1.00   0.25     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.29   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.58   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)      +1h,+8s   0.60   1.00   0.50     47.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
  10  service_scan(db)          +4h,+4s,+1net   0.69   1.00   0.75     72.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(mgmt)        +1h,+1s   0.71   1.00   0.75     12.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.71   1.00   0.75     -5.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.71   1.00   0.75     -5.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(db)               —   0.71   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)               —   0.71   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.71   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.71   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
