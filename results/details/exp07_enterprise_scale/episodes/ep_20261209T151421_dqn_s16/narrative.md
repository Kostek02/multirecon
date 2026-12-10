# Episode narrative: ep_20261209T151421_dqn_s16

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 16
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 0 | 0.00 | Q margin=2.3988 | redundant |
| 4 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.3844 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=24.308 | — |
| 7 | service_scan(user) | 16 | 0.25 | Q margin=5.9348 | — |
| 8 | host_discovery(server) | 7 | 0.25 | Q margin=1.8491 | — |
| 9 | pivot(host24) | 1 | 0.25 | Q margin=1.4906 | — |
| 10 | service_scan(server) | 8 | 0.50 | Q margin=3.3467 | — |
| 11 | subnet_discovery(db) | 4 | 0.75 | Q margin=1.0775 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.0837 | — |
| 13 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.4642 | redundant |
| 14 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.2746 | redundant |
| 15 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.1017 | redundant |
| 16 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.0092 | redundant |
| 17 | service_scan(db) | 3 | 0.75 | Q margin=0.0087 | — |
| 18 | service_scan(db) | 2 | 0.75 | Q margin=0.3175 | — |
| 19 | host_discovery(db) | 0 | 0.75 | Q margin=1.264 | redundant |

## ASCII summary

```
Episode: ep_20261209T151421_dqn_s16  strategy=dqn  seed=16  backend=stochastic_fixture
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
   3  service_scan(vpn)              —   0.12   1.00   0.00     -5.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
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
   7  service_scan(user)        +8h,+8s   0.46   1.00   0.25    117.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   8  host_discovery(server)       +7h   0.60   1.00   0.25     69.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.60   1.00   0.25     33.0      23
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)      +1h,+7s   0.62   1.00   0.50     42.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
  11  subnet_discovery(db)         +4h   0.71   1.00   0.75     38.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.73   1.00   0.75     12.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  subnet_discovery(db)           —   0.73   1.00   0.75     -4.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  subnet_discovery(db)           —   0.73   1.00   0.75     -4.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  subnet_discovery(db)           —   0.73   1.00   0.75     -4.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  subnet_discovery(db)           —   0.73   1.00   0.75     -4.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)             +3s   0.73   1.00   0.75     12.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  18  service_scan(db)          +1s,+1net   0.73   1.00   0.75     17.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  19  host_discovery(db)             —   0.73   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
