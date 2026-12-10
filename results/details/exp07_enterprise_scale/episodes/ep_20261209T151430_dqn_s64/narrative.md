# Episode narrative: ep_20261209T151430_dqn_s64

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 64
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=24.9776 | — |
| 3 | service_scan(mgmt) | 8 | 0.25 | Q margin=1.0415 | — |
| 4 | service_scan(vpn) | 8 | 0.25 | Q margin=3.2169 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=19.4045 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=2.8185 | — |
| 7 | service_scan(server) | 16 | 0.50 | Q margin=2.4322 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=12.109 | — |
| 9 | service_scan(db) | 9 | 0.75 | Q margin=2.0509 | — |
| 10 | service_scan(mgmt) | 0 | 0.75 | Q margin=3.1971 | redundant |
| 11 | service_scan(mgmt) | 2 | 0.75 | Q margin=3.541 | — |
| 12 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.9577 | redundant |
| 13 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.5481 | redundant |
| 14 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.0869 | redundant |
| 15 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.1829 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.4238 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.7865 | redundant |

## ASCII summary

```
Episode: ep_20261209T151430_dqn_s64  strategy=dqn  seed=64  backend=stochastic_fixture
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
   6  service_scan(user)        +8h,+8s   0.42   1.00   0.25    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  service_scan(server)      +8h,+8s   0.58   1.00   0.50    117.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=16
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(db)          +4h,+4s,+1net   0.67   1.00   0.75     72.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  10  service_scan(mgmt)             —   0.67   1.00   0.75     -5.0      18
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  service_scan(mgmt)        +1h,+1s   0.69   1.00   0.75     12.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
