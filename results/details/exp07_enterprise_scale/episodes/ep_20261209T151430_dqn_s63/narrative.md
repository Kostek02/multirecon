# Episode narrative: ep_20261209T151430_dqn_s63

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 63
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=3.9915 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 2 | 0.00 | Q margin=2.3988 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=4.8332 | — |
| 6 | service_scan(user) | 14 | 0.00 | Q margin=5.5263 | — |
| 7 | service_scan(server) | 12 | 0.25 | Q margin=3.5757 | — |
| 8 | service_scan(mgmt) | 8 | 0.50 | Q margin=1.7184 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=3.3537 | — |
| 10 | host_discovery(vpn) | 3 | 0.50 | Q margin=1.3118 | — |
| 11 | service_scan(server) | 4 | 0.50 | Q margin=0.7508 | — |
| 12 | service_scan(db) | 9 | 0.75 | Q margin=1.4596 | — |
| 13 | service_scan(vpn) | 3 | 0.75 | Q margin=1.7615 | — |
| 14 | subnet_discovery(mgmt) | 1 | 0.75 | Q margin=0.7948 | — |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=0.301 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=0.2554 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3139 | redundant |

## ASCII summary

```
Episode: ep_20261209T151430_dqn_s63  strategy=dqn  seed=63  backend=stochastic_fixture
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
   4  service_scan(vpn)         +1h,+1s   0.15   1.00   0.00     12.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.15   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.29   1.00   0.00    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  service_scan(server)      +6h,+6s   0.42   1.00   0.25     87.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=12
      scan_duration_ms=0
   8  service_scan(mgmt)        +4h,+4s   0.50   1.00   0.50     57.0      23
      valid_actions=17
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.50   1.00   0.50     33.0      21
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  host_discovery(vpn)          +3h   0.56   1.00   0.50     29.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  11  service_scan(server)      +2h,+2s   0.60   1.00   0.50     27.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  12  service_scan(db)          +4h,+4s,+1net   0.69   1.00   0.75     72.0      14
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  13  service_scan(vpn)            +3s   0.69   1.00   0.75     12.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  14  subnet_discovery(mgmt)       +1h   0.71   1.00   0.75      8.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.71   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.71   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.71   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
