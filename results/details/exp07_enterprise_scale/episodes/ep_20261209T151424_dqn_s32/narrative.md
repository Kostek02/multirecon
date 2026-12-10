# Episode narrative: ep_20261209T151424_dqn_s32

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 32
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 4 | 0.00 | Q margin=1.0303 | — |
| 4 | pivot(host07) | 2 | 0.00 | Q margin=3.0302 | — |
| 5 | service_scan(user) | 14 | 0.00 | Q margin=4.4452 | — |
| 6 | service_scan(server) | 14 | 0.25 | Q margin=3.7442 | — |
| 7 | pivot(host24) | 1 | 0.25 | Q margin=1.1138 | — |
| 8 | service_scan(mgmt) | 10 | 0.50 | Q margin=6.5609 | — |
| 9 | service_scan(vpn) | 2 | 0.50 | Q margin=0.291 | — |
| 10 | service_scan(server) | 2 | 0.50 | Q margin=1.2622 | — |
| 11 | service_scan(db) | 7 | 0.75 | Q margin=2.2047 | — |
| 12 | service_scan(vpn) | 2 | 0.75 | Q margin=2.0334 | — |
| 13 | service_scan(db) | 2 | 0.75 | Q margin=0.2537 | — |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.2537 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.3007 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2918 | redundant |

## ASCII summary

```
Episode: ep_20261209T151424_dqn_s32  strategy=dqn  seed=32  backend=stochastic_fixture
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
   4  pivot(host07)              +2net   0.15   1.00   0.00     68.0      35
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   5  service_scan(user)        +7h,+7s   0.29   1.00   0.00    102.0      32
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   6  service_scan(server)      +7h,+7s   0.44   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=14
      scan_duration_ms=0
   7  pivot(host24)              +1net   0.44   1.00   0.25     33.0      27
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(mgmt)        +5h,+5s   0.54   1.00   0.50     72.0      24
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   9  service_scan(vpn)         +1h,+1s   0.56   1.00   0.50     12.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  service_scan(server)      +1h,+1s   0.58   1.00   0.50     12.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  service_scan(db)          +3h,+3s,+1net   0.65   1.00   0.75     57.0      15
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  12  service_scan(vpn)         +1h,+1s   0.67   1.00   0.75     12.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=1
  13  service_scan(db)          +1h,+1s   0.69   1.00   0.75     12.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  14  service_scan(db)               —   0.69   1.00   0.75     -5.0       6
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)               —   0.69   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 16 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
