# Episode narrative: ep_20261209T151434_dqn_s83

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 83
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=29.3874 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.6107 | — |
| 4 | service_scan(mgmt) | 8 | 0.00 | Q margin=2.1987 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=27.0158 | — |
| 6 | service_scan(user) | 12 | 0.00 | Q margin=5.7297 | — |
| 7 | host_discovery(server) | 7 | 0.25 | Q margin=1.728 | — |
| 8 | host_discovery(server) | 0 | 0.25 | Q margin=0.1865 | redundant |
| 9 | pivot(host24) | 1 | 0.25 | Q margin=0.5913 | — |
| 10 | service_scan(server) | 7 | 0.25 | Q margin=2.6012 | — |
| 11 | subnet_discovery(db) | 4 | 0.50 | Q margin=0.698 | — |
| 12 | service_scan(db) | 5 | 0.50 | Q margin=1.2909 | — |
| 13 | service_scan(vpn) | 0 | 0.50 | Q margin=2.3738 | redundant |
| 14 | service_scan(vpn) | 0 | 0.50 | Q margin=2.0011 | redundant |
| 15 | service_scan(vpn) | 0 | 0.50 | Q margin=1.5381 | redundant |
| 16 | service_scan(vpn) | 0 | 0.50 | Q margin=1.4459 | redundant |
| 17 | service_scan(vpn) | 0 | 0.50 | Q margin=1.4386 | redundant |
| 18 | subnet_discovery(vpn) | 0 | 0.50 | Q margin=0.567 | redundant |

## ASCII summary

```
Episode: ep_20261209T151434_dqn_s83  strategy=dqn  seed=83  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +4h,+4s   0.27   1.00   0.00     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.40   1.00   0.00     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.54   1.00   0.25     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  host_discovery(server)         —   0.54   1.00   0.25     -3.0      27
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.54   1.00   0.25     33.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)      +1h,+6s   0.56   1.00   0.25     37.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  11  subnet_discovery(db)         +4h   0.65   1.00   0.50     38.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  12  service_scan(db)          +4s,+1net   0.65   1.00   0.50     32.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.65   1.00   0.50     -5.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.65   1.00   0.50     -5.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.65   1.00   0.50     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.65   1.00   0.50     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.65   1.00   0.50     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(vpn)          —   0.65   1.00   0.50     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
