# Episode narrative: ep_20261209T151427_dqn_s48

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 48
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=25.0472 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.0511 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=3.3521 | — |
| 5 | host_discovery(vpn) | 1 | 0.25 | Q margin=0.978 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=22.2601 | — |
| 7 | service_scan(user) | 14 | 0.25 | Q margin=5.9344 | — |
| 8 | host_discovery(server) | 8 | 0.50 | Q margin=2.2648 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=5.6115 | — |
| 10 | service_scan(server) | 7 | 0.50 | Q margin=5.6525 | — |
| 11 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.0181 | — |
| 12 | host_discovery(vpn) | 0 | 0.75 | Q margin=0.3986 | redundant |
| 13 | host_discovery(vpn) | 0 | 0.75 | Q margin=0.152 | redundant |
| 14 | service_scan(vpn) | 1 | 0.75 | Q margin=0.1406 | — |
| 15 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.5112 | redundant |
| 16 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.3436 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0637 | redundant |
| 18 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0036 | redundant |
| 19 | service_scan(db) | 4 | 0.75 | Q margin=0.0232 | — |
| 20 | service_scan(db) | 1 | 0.75 | Q margin=0.2272 | — |
| 21 | host_discovery(db) | 0 | 0.75 | Q margin=1.053 | redundant |

## ASCII summary

```
Episode: ep_20261209T151427_dqn_s48  strategy=dqn  seed=48  backend=stochastic_fixture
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
   3  service_scan(vpn)         +3h,+3s   0.17   1.00   0.00     42.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(mgmt)        +5h,+5s   0.27   1.00   0.25     72.0      34
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  host_discovery(vpn)          +1h   0.29   1.00   0.25      9.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.29   1.00   0.25     68.0      31
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   8  host_discovery(server)       +8h   0.60   1.00   0.50     79.0      27
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.60   1.00   0.50     33.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)         +7s   0.60   1.00   0.50     32.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  11  subnet_discovery(db)         +4h   0.69   1.00   0.75     38.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  12  host_discovery(vpn)            —   0.69   1.00   0.75     -3.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(vpn)            —   0.69   1.00   0.75     -3.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)            +1s   0.69   1.00   0.75      2.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  15  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  subnet_discovery(db)           —   0.69   1.00   0.75     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  service_scan(db)          +3s,+1net   0.69   1.00   0.75     27.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  20  service_scan(db)             +1s   0.69   1.00   0.75      2.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  21  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 21 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
