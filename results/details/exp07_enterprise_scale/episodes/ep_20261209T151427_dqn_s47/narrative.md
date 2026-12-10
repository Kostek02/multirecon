# Episode narrative: ep_20261209T151427_dqn_s47

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 47
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 8 | 0.00 | Q margin=1.2648 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=25.696 | — |
| 6 | service_scan(user) | 14 | 0.00 | Q margin=6.0236 | — |
| 7 | host_discovery(server) | 6 | 0.25 | Q margin=0.7121 | — |
| 8 | pivot(host24) | 1 | 0.25 | Q margin=1.413 | — |
| 9 | service_scan(server) | 10 | 0.25 | Q margin=7.3125 | — |
| 10 | service_scan(db) | 9 | 0.50 | Q margin=2.2542 | — |
| 11 | service_scan(vpn) | 0 | 0.50 | Q margin=1.9629 | redundant |
| 12 | service_scan(vpn) | 2 | 0.50 | Q margin=1.9629 | — |
| 13 | service_scan(vpn) | 0 | 0.50 | Q margin=1.9674 | redundant |
| 14 | service_scan(vpn) | 0 | 0.50 | Q margin=1.9648 | redundant |
| 15 | service_scan(vpn) | 0 | 0.50 | Q margin=1.7444 | redundant |
| 16 | service_scan(vpn) | 0 | 0.50 | Q margin=0.2338 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.50 | Q margin=0.6514 | redundant |

## ASCII summary

```
Episode: ep_20261209T151427_dqn_s47  strategy=dqn  seed=47  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +6h,+6s   0.12   1.00   0.00     87.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.12   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(vpn)         +3h,+3s   0.19   1.00   0.00     42.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(mgmt)        +4h,+4s   0.27   1.00   0.00     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.42   1.00   0.00    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +6h   0.54   1.00   0.25     59.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.54   1.00   0.25     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)      +2h,+8s   0.58   1.00   0.25     57.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
  10  service_scan(db)          +4h,+4s,+1net   0.67   1.00   0.50     72.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(vpn)              —   0.67   1.00   0.50     -5.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(vpn)         +1h,+1s   0.69   1.00   0.50     12.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.69   1.00   0.50     -5.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.69   1.00   0.50     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.69   1.00   0.50     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.69   1.00   0.50     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.69   1.00   0.50     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
