# Episode narrative: ep_20261209T151429_dqn_s58

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 58
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 4 | 0.00 | Q margin=1.0303 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.2604 | — |
| 5 | service_scan(vpn) | 4 | 0.25 | Q margin=1.0775 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=30.7701 | — |
| 7 | service_scan(user) | 14 | 0.25 | Q margin=4.7663 | — |
| 8 | host_discovery(server) | 8 | 0.50 | Q margin=2.3258 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=7.0119 | — |
| 10 | service_scan(server) | 7 | 0.50 | Q margin=2.2576 | — |
| 11 | service_scan(db) | 5 | 0.75 | Q margin=1.9748 | — |
| 12 | subnet_discovery(db) | 2 | 0.75 | Q margin=0.6003 | — |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=1.4332 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.2577 | redundant |
| 15 | service_scan(db) | 2 | 0.75 | Q margin=0.0269 | — |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2918 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.2782 | redundant |

## ASCII summary

```
Episode: ep_20261209T151429_dqn_s58  strategy=dqn  seed=58  backend=stochastic_fixture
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
   3  service_scan(vpn)         +2h,+2s   0.15   1.00   0.00     27.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   4  service_scan(mgmt)        +5h,+5s   0.25   1.00   0.25     72.0      34
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  service_scan(vpn)         +2h,+2s   0.29   1.00   0.25     27.0      31
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.29   1.00   0.25     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   8  host_discovery(server)       +8h   0.60   1.00   0.50     79.0      25
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.60   1.00   0.50     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)         +7s   0.60   1.00   0.50     32.0      20
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  11  service_scan(db)          +2h,+2s,+1net   0.65   1.00   0.75     42.0      17
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  12  subnet_discovery(db)         +2h   0.69   1.00   0.75     18.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)             +2s   0.69   1.00   0.75      7.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
