# Episode narrative: ep_20261209T151421_dqn_s15

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 15
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=19.697 | — |
| 3 | service_scan(mgmt) | 8 | 0.00 | Q margin=0.7334 | — |
| 4 | service_scan(vpn) | 4 | 0.00 | Q margin=0.9144 | — |
| 5 | host_discovery(vpn) | 2 | 0.00 | Q margin=1.0336 | — |
| 6 | pivot(host07) | 2 | 0.00 | Q margin=19.4603 | — |
| 7 | service_scan(user) | 8 | 0.00 | Q margin=5.9012 | — |
| 8 | service_scan(server) | 12 | 0.25 | Q margin=2.9961 | — |
| 9 | host_discovery(server) | 2 | 0.25 | Q margin=0.6399 | — |
| 10 | pivot(host24) | 1 | 0.25 | Q margin=2.107 | — |
| 11 | subnet_discovery(user) | 3 | 0.25 | Q margin=0.0592 | — |
| 12 | service_scan(db) | 7 | 0.50 | Q margin=0.8047 | — |
| 13 | service_scan(vpn) | 2 | 0.50 | Q margin=3.0943 | — |
| 14 | service_scan(user) | 5 | 0.50 | Q margin=1.7142 | — |
| 15 | service_scan(db) | 2 | 0.50 | Q margin=0.4631 | — |
| 16 | service_scan(mgmt) | 2 | 0.75 | Q margin=2.7105 | — |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.8771 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.6145 | redundant |

## ASCII summary

```
Episode: ep_20261209T151421_dqn_s15  strategy=dqn  seed=15  backend=stochastic_fixture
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
   4  service_scan(vpn)         +2h,+2s   0.21   1.00   0.00     27.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  host_discovery(vpn)          +2h   0.25   1.00   0.00     19.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.25   1.00   0.00     68.0      31
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +4h,+4s   0.33   1.00   0.00     57.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(server)      +6h,+6s   0.46   1.00   0.25     87.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=12
      scan_duration_ms=0
   9  host_discovery(server)       +2h   0.50   1.00   0.25     19.0      24
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.50   1.00   0.25     33.0      22
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  subnet_discovery(user)       +3h   0.56   1.00   0.25     28.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  12  service_scan(db)          +3h,+3s,+1net   0.62   1.00   0.50     57.0      17
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  13  service_scan(vpn)            +2s   0.62   1.00   0.50      7.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(user)        +1h,+4s   0.65   1.00   0.50     27.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  15  service_scan(db)          +1h,+1s   0.67   1.00   0.50     12.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  16  service_scan(mgmt)        +1h,+1s   0.69   1.00   0.75     12.0       5
      valid_actions=22
      step_outcome: Δcrit=0.25 facts=2
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
