# Episode narrative: ep_20261209T151418_dqn_s5

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 5
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=24.9776 | — |
| 3 | service_scan(mgmt) | 8 | 0.25 | Q margin=1.0415 | — |
| 4 | service_scan(vpn) | 6 | 0.25 | Q margin=3.236 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=10.5158 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=4.7876 | — |
| 7 | host_discovery(server) | 5 | 0.25 | Q margin=1.05 | — |
| 8 | service_scan(server) | 11 | 0.50 | Q margin=0.0314 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=2.8075 | — |
| 10 | host_discovery(mgmt) | 1 | 0.50 | Q margin=0.7083 | — |
| 11 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.8822 | redundant |
| 12 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.2287 | redundant |
| 13 | service_scan(db) | 6 | 0.50 | Q margin=0.3906 | — |
| 14 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.6221 | redundant |
| 15 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.6221 | redundant |
| 16 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.6221 | redundant |
| 17 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.5717 | redundant |
| 18 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.6569 | redundant |
| 19 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.5455 | redundant |
| 20 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.2734 | redundant |
| 21 | subnet_discovery(mgmt) | 0 | 0.50 | Q margin=0.0672 | redundant |
| 22 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.352 | redundant |

## ASCII summary

```
Episode: ep_20261209T151418_dqn_s5  strategy=dqn  seed=5  backend=stochastic_fixture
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
   4  service_scan(vpn)         +3h,+3s   0.23   1.00   0.25     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.23   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.38   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +5h   0.48   1.00   0.25     49.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   8  service_scan(server)      +3h,+8s   0.54   1.00   0.50     67.0      25
      valid_actions=17
      step_outcome: Δcrit=0.25 facts=11
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.54   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  host_discovery(mgmt)         +1h   0.56   1.00   0.50      9.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  11  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(mgmt)           —   0.56   1.00   0.50     -3.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(db)          +3h,+3s   0.62   1.00   0.50     42.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  14  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0       5
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0       3
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  21  subnet_discovery(mgmt)         —   0.62   1.00   0.50     -4.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  22  host_discovery(mgmt)           —   0.62   1.00   0.50     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 22 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
