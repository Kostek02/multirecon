# Episode narrative: ep_20261209T151428_dqn_s53

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 53
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=20.7857 | — |
| 3 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.4549 | — |
| 4 | host_discovery(vpn) | 4 | 0.25 | Q margin=0.4258 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=16.9296 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=5.9012 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=1.4159 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=7.2728 | — |
| 9 | service_scan(user) | 2 | 0.50 | Q margin=2.094 | — |
| 10 | service_scan(db) | 9 | 0.75 | Q margin=2.463 | — |
| 11 | service_scan(vpn) | 3 | 0.75 | Q margin=2.9596 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=3.9287 | — |
| 13 | service_scan(vpn) | 1 | 0.75 | Q margin=3.0706 | — |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=4.1357 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=4.3254 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=4.2705 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=4.2671 | redundant |
| 18 | host_discovery(vpn) | 0 | 0.75 | Q margin=2.0541 | redundant |

## ASCII summary

```
Episode: ep_20261209T151428_dqn_s53  strategy=dqn  seed=53  backend=stochastic_fixture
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
   4  host_discovery(vpn)          +4h   0.25   1.00   0.25     39.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.25     68.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.40   1.00   0.25    102.0      31
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.54   1.00   0.50     69.0      30
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.54   1.00   0.50     33.0      28
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(user)        +1h,+1s   0.56   1.00   0.50     12.0      25
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  service_scan(db)          +4h,+4s,+1net   0.65   1.00   0.75     72.0      22
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(vpn)            +3s   0.65   1.00   0.75     12.0      19
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.67   1.00   0.75     12.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(vpn)            +1s   0.67   1.00   0.75      2.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(vpn)            —   0.67   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
