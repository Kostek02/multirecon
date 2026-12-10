# Episode narrative: ep_20261209T151431_dqn_s67

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 67
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=4.9673 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 4 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 8 | 0.25 | Q margin=2.0562 | — |
| 6 | host_discovery(vpn) | 1 | 0.25 | Q margin=0.6723 | — |
| 7 | host_discovery(vpn) | 1 | 0.25 | Q margin=1.3492 | — |
| 8 | pivot(host07) | 2 | 0.25 | Q margin=24.7468 | — |
| 9 | service_scan(user) | 14 | 0.25 | Q margin=4.7663 | — |
| 10 | host_discovery(server) | 6 | 0.25 | Q margin=0.7849 | — |
| 11 | pivot(host24) | 1 | 0.25 | Q margin=5.2655 | — |
| 12 | host_discovery(db) | 4 | 0.50 | Q margin=1.4276 | — |
| 13 | service_scan(vpn) | 2 | 0.50 | Q margin=0.9881 | — |
| 14 | service_scan(db) | 5 | 0.50 | Q margin=0.4848 | — |
| 15 | service_scan(mgmt) | 2 | 0.50 | Q margin=4.1889 | — |
| 16 | service_scan(vpn) | 0 | 0.50 | Q margin=4.4045 | redundant |
| 17 | service_scan(vpn) | 0 | 0.50 | Q margin=4.4301 | redundant |
| 18 | service_scan(vpn) | 0 | 0.50 | Q margin=4.4853 | redundant |
| 19 | subnet_discovery(vpn) | 0 | 0.50 | Q margin=4.288 | redundant |

## ASCII summary

```
Episode: ep_20261209T151431_dqn_s67  strategy=dqn  seed=67  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.08   1.00   0.00     57.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.12   1.00   0.00     27.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   4  service_scan(vpn)         +2h,+2s   0.17   1.00   0.00     27.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  service_scan(mgmt)        +4h,+4s   0.25   1.00   0.25     57.0      31
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   6  host_discovery(vpn)          +1h   0.27   1.00   0.25      9.0      30
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  host_discovery(vpn)          +1h   0.29   1.00   0.25      9.0      29
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  pivot(host07)              +2net   0.29   1.00   0.25     68.0      27
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   9  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      24
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
  10  host_discovery(server)       +6h   0.56   1.00   0.25     59.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  pivot(host24)              +1net   0.56   1.00   0.25     33.0      21
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  12  host_discovery(db)           +4h   0.65   1.00   0.50     39.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  13  service_scan(vpn)            +2s   0.65   1.00   0.50      7.0      17
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(db)          +4s,+1net   0.65   1.00   0.50     32.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  15  service_scan(mgmt)        +1h,+1s   0.67   1.00   0.50     12.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.67   1.00   0.50     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.67   1.00   0.50     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  service_scan(vpn)              —   0.67   1.00   0.50     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  subnet_discovery(vpn)          —   0.67   1.00   0.50     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
