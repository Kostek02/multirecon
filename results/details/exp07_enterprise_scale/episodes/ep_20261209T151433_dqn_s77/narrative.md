# Episode narrative: ep_20261209T151433_dqn_s77

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 77
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=1.2648 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=27.0906 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=5.9012 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=1.8726 | — |
| 8 | service_scan(server) | 7 | 0.50 | Q margin=7.8893 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=7.0617 | — |
| 10 | service_scan(db) | 9 | 0.75 | Q margin=2.1894 | — |
| 11 | service_scan(vpn) | 2 | 0.75 | Q margin=2.3738 | — |
| 12 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.4352 | redundant |
| 13 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=0.0596 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=0.3186 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=0.8585 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.36 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3168 | redundant |
| 18 | host_discovery(db) | 0 | 0.75 | Q margin=1.2624 | redundant |

## ASCII summary

```
Episode: ep_20261209T151433_dqn_s77  strategy=dqn  seed=77  backend=stochastic_fixture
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
   8  service_scan(server)      +1h,+6s   0.62   1.00   0.50     37.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.62   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(db)          +4h,+4s,+1net   0.71   1.00   0.75     72.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(vpn)         +1h,+1s   0.73   1.00   0.75     12.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  subnet_discovery(vpn)          —   0.73   1.00   0.75     -4.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(vpn)          —   0.73   1.00   0.75     -4.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.73   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.73   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.73   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.73   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)             —   0.73   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
