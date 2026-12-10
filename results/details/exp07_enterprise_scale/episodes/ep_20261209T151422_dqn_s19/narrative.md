# Episode narrative: ep_20261209T151422_dqn_s19

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 19
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=28.7222 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=0.9756 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.6138 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=27.8934 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=4.7663 | — |
| 7 | host_discovery(server) | 7 | 0.25 | Q margin=2.0396 | — |
| 8 | pivot(host24) | 1 | 0.25 | Q margin=2.9524 | — |
| 9 | service_scan(server) | 9 | 0.50 | Q margin=4.0286 | — |
| 10 | subnet_discovery(db) | 3 | 0.50 | Q margin=0.4642 | — |
| 11 | service_scan(db) | 6 | 0.75 | Q margin=1.5755 | — |
| 12 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=1.5649 | redundant |
| 13 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=1.4909 | redundant |
| 14 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=1.2352 | redundant |
| 15 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.596 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3805 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3175 | redundant |
| 18 | service_scan(db) | 0 | 0.75 | Q margin=0.2944 | redundant |
| 19 | host_discovery(db) | 0 | 0.75 | Q margin=0.9725 | redundant |

## ASCII summary

```
Episode: ep_20261209T151422_dqn_s19  strategy=dqn  seed=19  backend=stochastic_fixture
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
   6  service_scan(user)        +8h,+8s   0.46   1.00   0.25    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.60   1.00   0.25     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.60   1.00   0.25     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)      +1h,+8s   0.62   1.00   0.50     47.0      23
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  10  subnet_discovery(db)         +3h   0.69   1.00   0.50     28.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  11  service_scan(db)          +1h,+4s,+1net   0.71   1.00   0.75     42.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
  12  subnet_discovery(vpn)          —   0.71   1.00   0.75     -4.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(vpn)          —   0.71   1.00   0.75     -4.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(vpn)          —   0.71   1.00   0.75     -4.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(vpn)          —   0.71   1.00   0.75     -4.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.71   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.71   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  service_scan(db)               —   0.71   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(db)             —   0.71   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
