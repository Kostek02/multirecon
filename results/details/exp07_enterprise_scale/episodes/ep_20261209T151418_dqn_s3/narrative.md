# Episode narrative: ep_20261209T151418_dqn_s3

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 3
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 4 | pivot(host07) | 2 | 0.00 | Q margin=4.3537 | — |
| 5 | service_scan(user) | 14 | 0.00 | Q margin=1.7793 | — |
| 6 | service_scan(server) | 10 | 0.00 | Q margin=2.0049 | — |
| 7 | host_discovery(mgmt) | 3 | 0.00 | Q margin=0.8811 | — |
| 8 | pivot(host24) | 1 | 0.00 | Q margin=5.2323 | — |
| 9 | service_scan(mgmt) | 7 | 0.25 | Q margin=1.5324 | — |
| 10 | service_scan(server) | 4 | 0.50 | Q margin=2.8336 | — |
| 11 | host_discovery(db) | 4 | 0.75 | Q margin=0.0998 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=2.9365 | redundant |
| 13 | service_scan(vpn) | 2 | 0.75 | Q margin=3.2409 | — |
| 14 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2073 | redundant |
| 15 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2469 | redundant |
| 16 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.1008 | redundant |
| 17 | service_scan(db) | 3 | 0.75 | Q margin=0.3318 | — |
| 18 | service_scan(vpn) | 0 | 0.75 | Q margin=0.2946 | redundant |
| 19 | host_discovery(db) | 0 | 0.75 | Q margin=1.0564 | redundant |

## ASCII summary

```
Episode: ep_20261209T151418_dqn_s3  strategy=dqn  seed=3  backend=stochastic_fixture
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
   4  pivot(host07)              +2net   0.19   1.00   0.00     68.0      35
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   5  service_scan(user)        +7h,+7s   0.33   1.00   0.00    102.0      32
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   6  service_scan(server)      +5h,+5s   0.44   1.00   0.00     72.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   7  host_discovery(mgmt)         +3h   0.50   1.00   0.00     29.0      28
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.50   1.00   0.00     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(mgmt)        +2h,+5s   0.54   1.00   0.25     42.0      23
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=1
  10  service_scan(server)      +2h,+2s   0.58   1.00   0.50     27.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  11  host_discovery(db)           +4h   0.67   1.00   0.75     39.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)         +1h,+1s   0.69   1.00   0.75     12.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)             +3s   0.69   1.00   0.75     12.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  18  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
