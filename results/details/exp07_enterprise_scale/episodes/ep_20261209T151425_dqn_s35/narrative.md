# Episode narrative: ep_20261209T151425_dqn_s35

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 35
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=24.9776 | — |
| 3 | service_scan(mgmt) | 8 | 0.00 | Q margin=1.0415 | — |
| 4 | service_scan(vpn) | 6 | 0.00 | Q margin=3.2169 | — |
| 5 | service_scan(vpn) | 2 | 0.00 | Q margin=0.4265 | — |
| 6 | pivot(host07) | 2 | 0.00 | Q margin=27.7871 | — |
| 7 | service_scan(user) | 12 | 0.00 | Q margin=4.7478 | — |
| 8 | host_discovery(server) | 6 | 0.25 | Q margin=1.5829 | — |
| 9 | service_scan(server) | 9 | 0.25 | Q margin=1.1668 | — |
| 10 | pivot(host24) | 1 | 0.25 | Q margin=7.3739 | — |
| 11 | service_scan(db) | 0 | 0.25 | Q margin=1.1269 | redundant |
| 12 | service_scan(db) | 7 | 0.50 | Q margin=1.2654 | — |
| 13 | service_scan(mgmt) | 2 | 0.75 | Q margin=1.0329 | — |
| 14 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.3303 | redundant |
| 15 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.5515 | redundant |
| 16 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.3183 | redundant |
| 17 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.064 | redundant |
| 18 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.0344 | redundant |
| 19 | host_discovery(mgmt) | 0 | 0.75 | Q margin=0.061 | redundant |

## ASCII summary

```
Episode: ep_20261209T151425_dqn_s35  strategy=dqn  seed=35  backend=stochastic_fixture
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
   3  service_scan(mgmt)        +4h,+4s   0.17   1.00   0.00     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  service_scan(vpn)         +3h,+3s   0.23   1.00   0.00     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  service_scan(vpn)         +1h,+1s   0.25   1.00   0.00     12.0      31
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.25   1.00   0.00     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +6h,+6s   0.38   1.00   0.00     87.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  host_discovery(server)       +6h   0.50   1.00   0.25     59.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   9  service_scan(server)      +2h,+7s   0.54   1.00   0.25     52.0      22
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.54   1.00   0.25     33.0      20
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(db)               —   0.54   1.00   0.25     -5.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(db)          +3h,+3s,+1net   0.60   1.00   0.50     57.0      14
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  13  service_scan(mgmt)        +1h,+1s   0.62   1.00   0.75     12.0      11
      valid_actions=22
      step_outcome: Δcrit=0.25 facts=2
      scan_duration_ms=0
  14  subnet_discovery(mgmt)         —   0.62   1.00   0.75     -4.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(mgmt)         —   0.62   1.00   0.75     -4.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(mgmt)         —   0.62   1.00   0.75     -4.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(mgmt)         —   0.62   1.00   0.75     -4.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(mgmt)         —   0.62   1.00   0.75     -4.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(mgmt)           —   0.62   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
