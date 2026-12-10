# Episode narrative: ep_20261209T151424_dqn_s31

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 31
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=9.7659 | redundant |
| 2 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.3844 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=30.5759 | — |
| 7 | service_scan(user) | 12 | 0.25 | Q margin=4.7662 | — |
| 8 | host_discovery(server) | 6 | 0.50 | Q margin=1.9073 | — |
| 9 | service_scan(server) | 9 | 0.50 | Q margin=2.1133 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=12.7906 | — |
| 11 | service_scan(db) | 9 | 0.75 | Q margin=1.8829 | — |
| 12 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.2 | redundant |
| 13 | subnet_discovery(mgmt) | 0 | 0.75 | Q margin=0.1721 | redundant |
| 14 | subnet_discovery(mgmt) | 1 | 0.75 | Q margin=0.095 | — |
| 15 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.3073 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2653 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3171 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2907 | redundant |

## ASCII summary

```
Episode: ep_20261209T151424_dqn_s31  strategy=dqn  seed=31  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   1.00   0.00     -5.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   2  service_scan(dmz)         +6h,+6s   0.12   1.00   0.00     87.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   4  service_scan(vpn)         +4h,+4s   0.21   1.00   0.00     57.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  service_scan(mgmt)        +4h,+4s   0.29   1.00   0.25     57.0      31
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.29   1.00   0.25     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +6h,+6s   0.42   1.00   0.25     87.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  host_discovery(server)       +6h   0.54   1.00   0.50     59.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   9  service_scan(server)      +2h,+7s   0.58   1.00   0.50     52.0      22
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.58   1.00   0.50     33.0      20
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(db)          +4h,+4s,+1net   0.67   1.00   0.75     72.0      17
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  12  subnet_discovery(mgmt)         —   0.67   1.00   0.75     -4.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  subnet_discovery(mgmt)         —   0.67   1.00   0.75     -4.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(mgmt)       +1h   0.69   1.00   0.75      8.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  15  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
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
