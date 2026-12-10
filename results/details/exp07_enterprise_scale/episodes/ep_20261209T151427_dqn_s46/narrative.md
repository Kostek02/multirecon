# Episode narrative: ep_20261209T151427_dqn_s46

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 46
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=1.0303 | — |
| 4 | service_scan(mgmt) | 4 | 0.25 | Q margin=2.2338 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=12.7469 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=2.093 | — |
| 7 | service_scan(server) | 14 | 0.50 | Q margin=3.9816 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=8.0177 | — |
| 9 | service_scan(db) | 9 | 0.75 | Q margin=3.2628 | — |
| 10 | service_scan(mgmt) | 6 | 0.75 | Q margin=6.6865 | — |
| 11 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.8838 | redundant |
| 12 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.7433 | redundant |
| 13 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.6565 | redundant |
| 14 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.5069 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.0472 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.2804 | redundant |

## ASCII summary

```
Episode: ep_20261209T151427_dqn_s46  strategy=dqn  seed=46  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +2h,+2s   0.23   1.00   0.25     27.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.23   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +8h,+8s   0.40   1.00   0.25    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  service_scan(server)      +7h,+7s   0.54   1.00   0.50    102.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=14
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.54   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(db)          +4h,+4s,+1net   0.62   1.00   0.75     72.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  10  service_scan(mgmt)        +3h,+3s   0.69   1.00   0.75     42.0      18
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0      15
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0      12
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0       9
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0       6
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
