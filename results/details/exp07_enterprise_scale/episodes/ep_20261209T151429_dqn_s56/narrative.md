# Episode narrative: ep_20261209T151429_dqn_s56

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 56
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=28.7222 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=0.9756 | — |
| 4 | service_scan(mgmt) | 8 | 0.00 | Q margin=4.1861 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=24.2507 | — |
| 6 | service_scan(user) | 16 | 0.00 | Q margin=5.8588 | — |
| 7 | host_discovery(server) | 8 | 0.25 | Q margin=1.4978 | — |
| 8 | pivot(host24) | 1 | 0.25 | Q margin=6.1236 | — |
| 9 | service_scan(server) | 7 | 0.25 | Q margin=4.4519 | — |
| 10 | service_scan(db) | 9 | 0.50 | Q margin=2.3041 | — |
| 11 | service_scan(vpn) | 0 | 0.50 | Q margin=1.2016 | redundant |
| 12 | service_scan(vpn) | 2 | 0.50 | Q margin=1.4048 | — |
| 13 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.9993 | — |
| 14 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=1.3561 | redundant |
| 15 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=1.0058 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3724 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3168 | redundant |
| 18 | host_discovery(db) | 0 | 0.75 | Q margin=0.7162 | redundant |

## ASCII summary

```
Episode: ep_20261209T151429_dqn_s56  strategy=dqn  seed=56  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +4h,+4s   0.25   1.00   0.00     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +8h,+8s   0.42   1.00   0.00    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  host_discovery(server)       +8h   0.58   1.00   0.25     79.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.25     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)         +7s   0.58   1.00   0.25     32.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  10  service_scan(db)          +4h,+4s,+1net   0.67   1.00   0.50     72.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(vpn)              —   0.67   1.00   0.50     -5.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(vpn)         +1h,+1s   0.69   1.00   0.50     12.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(mgmt)        +1h,+1s   0.71   1.00   0.75     12.0      11
      valid_actions=22
      step_outcome: Δcrit=0.25 facts=2
      scan_duration_ms=0
  14  subnet_discovery(vpn)          —   0.71   1.00   0.75     -4.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(vpn)          —   0.71   1.00   0.75     -4.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.71   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.71   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)             —   0.71   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
