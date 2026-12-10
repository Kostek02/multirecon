# Episode narrative: ep_20261209T151434_dqn_s86

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 86
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 8 | 0.25 | Q margin=1.2648 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=24.2481 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=6.0676 | — |
| 7 | host_discovery(server) | 8 | 0.50 | Q margin=1.7943 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=8.401 | — |
| 9 | service_scan(server) | 7 | 0.50 | Q margin=0.3997 | — |
| 10 | service_scan(db) | 0 | 0.50 | Q margin=2.0249 | redundant |
| 11 | service_scan(db) | 5 | 0.75 | Q margin=2.2434 | — |
| 12 | service_scan(vpn) | 2 | 0.75 | Q margin=2.4415 | — |
| 13 | subnet_discovery(db) | 2 | 0.75 | Q margin=1.2786 | — |
| 14 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.0168 | — |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=0.3906 | redundant |
| 16 | service_scan(db) | 2 | 0.75 | Q margin=0.3175 | — |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3048 | redundant |

## ASCII summary

```
Episode: ep_20261209T151434_dqn_s86  strategy=dqn  seed=86  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +4h,+4s   0.27   1.00   0.25     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.42   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +8h   0.58   1.00   0.50     79.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)         +7s   0.58   1.00   0.50     32.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  10  service_scan(db)               —   0.58   1.00   0.50     -5.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  service_scan(db)          +2h,+2s,+1net   0.62   1.00   0.75     42.0      17
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  12  service_scan(vpn)         +1h,+1s   0.65   1.00   0.75     12.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  subnet_discovery(db)         +2h   0.69   1.00   0.75     18.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(mgmt)        +1h,+1s   0.71   1.00   0.75     12.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.71   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)             +2s   0.71   1.00   0.75      7.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  17  service_scan(db)               —   0.71   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
