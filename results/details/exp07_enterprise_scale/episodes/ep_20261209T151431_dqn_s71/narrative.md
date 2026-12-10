# Episode narrative: ep_20261209T151431_dqn_s71

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 71
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=24.9776 | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | Q margin=1.0415 | — |
| 4 | service_scan(vpn) | 8 | 0.25 | Q margin=3.246 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=25.1425 | — |
| 6 | service_scan(user) | 10 | 0.25 | Q margin=3.8904 | — |
| 7 | host_discovery(server) | 8 | 0.50 | Q margin=1.0533 | — |
| 8 | service_scan(server) | 8 | 0.50 | Q margin=2.5693 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=2.4317 | — |
| 10 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.1622 | redundant |
| 11 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.1641 | redundant |
| 12 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.1641 | redundant |
| 13 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.1641 | redundant |
| 14 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.1641 | redundant |
| 15 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.1641 | redundant |
| 16 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.2189 | redundant |
| 17 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.3326 | redundant |
| 18 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.4025 | redundant |
| 19 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.6903 | redundant |
| 20 | service_scan(db) | 7 | 0.75 | Q margin=0.2815 | — |
| 21 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.2743 | redundant |
| 22 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.4333 | redundant |
| 23 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.268 | redundant |
| 24 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.1552 | redundant |
| 25 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.5758 | redundant |

## ASCII summary

```
Episode: ep_20261209T151431_dqn_s71  strategy=dqn  seed=71  backend=stochastic_fixture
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
   3  service_scan(mgmt)        +5h,+5s   0.19   1.00   0.25     72.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   4  service_scan(vpn)         +4h,+4s   0.27   1.00   0.25     57.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +5h,+5s   0.38   1.00   0.25     72.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   7  host_discovery(server)       +8h   0.54   1.00   0.50     79.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   8  service_scan(server)         +8s   0.54   1.00   0.50     37.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.54   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(mgmt)           —   0.54   1.00   0.50     -3.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  service_scan(db)          +3h,+3s,+1net   0.60   1.00   0.75     57.0      10
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  21  subnet_discovery(mgmt)         —   0.60   1.00   0.75     -4.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  22  subnet_discovery(mgmt)         —   0.60   1.00   0.75     -4.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  23  subnet_discovery(mgmt)         —   0.60   1.00   0.75     -4.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  24  subnet_discovery(mgmt)         —   0.60   1.00   0.75     -4.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  25  subnet_discovery(mgmt)         —   0.60   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 25 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
