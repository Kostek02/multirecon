# Episode narrative: ep_20261209T151433_dqn_s82

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 82
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.0303 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.2338 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=29.2873 | — |
| 6 | service_scan(user) | 0 | 0.25 | Q margin=4.7663 | redundant |
| 7 | service_scan(user) | 14 | 0.25 | Q margin=4.7663 | — |
| 8 | host_discovery(server) | 6 | 0.25 | Q margin=1.7779 | — |
| 9 | service_scan(server) | 6 | 0.50 | Q margin=0.7112 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=5.1842 | — |
| 11 | subnet_discovery(db) | 3 | 0.75 | Q margin=0.4084 | — |
| 12 | service_scan(db) | 6 | 0.75 | Q margin=1.6393 | — |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=3.3977 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=3.4541 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=3.1204 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=2.815 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=1.7522 | redundant |

## ASCII summary

```
Episode: ep_20261209T151433_dqn_s82  strategy=dqn  seed=82  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +5h,+5s   0.29   1.00   0.25     72.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.29   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)             —   0.29   1.00   0.25     -5.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   8  host_discovery(server)       +6h   0.56   1.00   0.25     59.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  service_scan(server)      +1h,+5s   0.58   1.00   0.50     32.0      22
      valid_actions=17
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.58   1.00   0.50     33.0      20
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  subnet_discovery(db)         +3h   0.65   1.00   0.75     28.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  12  service_scan(db)          +1h,+4s,+1net   0.67   1.00   0.75     42.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
