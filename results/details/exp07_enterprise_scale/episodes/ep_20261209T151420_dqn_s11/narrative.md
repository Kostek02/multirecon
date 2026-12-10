# Episode narrative: ep_20261209T151420_dqn_s11

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 11
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=3.9915 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 10 | 0.25 | Q margin=0.3844 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=32.521 | — |
| 7 | service_scan(user) | 12 | 0.25 | Q margin=4.8275 | — |
| 8 | host_discovery(server) | 7 | 0.50 | Q margin=2.2751 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=5.1538 | — |
| 10 | service_scan(server) | 0 | 0.50 | Q margin=6.5354 | redundant |
| 11 | service_scan(server) | 7 | 0.50 | Q margin=7.102 | — |
| 12 | subnet_discovery(db) | 3 | 0.50 | Q margin=0.615 | — |
| 13 | service_scan(db) | 6 | 0.75 | Q margin=0.3884 | — |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.3666 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=0.3296 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.0049 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.2291 | redundant |

## ASCII summary

```
Episode: ep_20261209T151420_dqn_s11  strategy=dqn  seed=11  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.10   1.00   0.00     72.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.12   1.00   0.00     12.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   4  service_scan(vpn)         +4h,+4s   0.21   1.00   0.00     57.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  service_scan(mgmt)        +5h,+5s   0.31   1.00   0.25     72.0      31
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.31   1.00   0.25     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +6h,+6s   0.44   1.00   0.25     87.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  host_discovery(server)       +7h   0.58   1.00   0.50     69.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.58   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)           —   0.58   1.00   0.50     -5.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  service_scan(server)      +1h,+6s   0.60   1.00   0.50     37.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  12  subnet_discovery(db)         +3h   0.67   1.00   0.50     28.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  13  service_scan(db)          +1h,+4s,+1net   0.69   1.00   0.75     42.0      12
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
