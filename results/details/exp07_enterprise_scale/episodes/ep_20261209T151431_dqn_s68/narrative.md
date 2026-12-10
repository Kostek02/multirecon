# Episode narrative: ep_20261209T151431_dqn_s68

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=25.7437 | — |
| 3 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.2975 | — |
| 4 | service_scan(vpn) | 8 | 0.25 | Q margin=2.7595 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=16.9446 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=3.8506 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=1.1137 | — |
| 8 | host_discovery(server) | 1 | 0.50 | Q margin=3.4335 | — |
| 9 | host_discovery(server) | 0 | 0.50 | Q margin=1.3268 | redundant |
| 10 | host_discovery(server) | 0 | 0.50 | Q margin=1.0604 | redundant |
| 11 | host_discovery(server) | 0 | 0.50 | Q margin=0.3739 | redundant |
| 12 | pivot(host24) | 1 | 0.50 | Q margin=0.411 | — |
| 13 | service_scan(server) | 7 | 0.50 | Q margin=2.178 | — |
| 14 | host_discovery(mgmt) | 1 | 0.50 | Q margin=0.1515 | — |
| 15 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.9066 | — |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=0.3044 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=0.5231 | redundant |
| 18 | service_scan(vpn) | 0 | 0.75 | Q margin=0.7445 | redundant |
| 19 | service_scan(vpn) | 0 | 0.75 | Q margin=0.7042 | redundant |
| 20 | service_scan(db) | 4 | 0.75 | Q margin=0.2656 | — |
| 21 | host_discovery(mgmt) | 0 | 0.75 | Q margin=0.1339 | redundant |

## ASCII summary

```
Episode: ep_20261209T151431_dqn_s68  strategy=dqn  seed=68  backend=stochastic_fixture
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
   4  service_scan(vpn)         +4h,+4s   0.25   1.00   0.25     57.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.38   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.52   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  host_discovery(server)       +1h   0.54   1.00   0.50      9.0      27
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   9  host_discovery(server)         —   0.54   1.00   0.50     -3.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(server)         —   0.54   1.00   0.50     -3.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(server)         —   0.54   1.00   0.50     -3.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  pivot(host24)              +1net   0.54   1.00   0.50     33.0      22
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  13  service_scan(server)         +7s   0.54   1.00   0.50     32.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  14  host_discovery(mgmt)         +1h   0.56   1.00   0.50      9.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  15  subnet_discovery(db)         +4h   0.65   1.00   0.75     38.0      16
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.65   1.00   0.75     -5.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.65   1.00   0.75     -5.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  service_scan(vpn)              —   0.65   1.00   0.75     -5.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  service_scan(vpn)              —   0.65   1.00   0.75     -5.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  service_scan(db)          +3s,+1net   0.65   1.00   0.75     27.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  21  host_discovery(mgmt)           —   0.65   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 21 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
