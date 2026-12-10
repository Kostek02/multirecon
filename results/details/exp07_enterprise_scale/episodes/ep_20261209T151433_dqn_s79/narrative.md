# Episode narrative: ep_20261209T151433_dqn_s79

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 79
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 6 | 0.25 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=21.6221 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=3.0646 | — |
| 7 | service_scan(server) | 12 | 0.50 | Q margin=1.2601 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=7.2025 | — |
| 9 | subnet_discovery(db) | 3 | 0.50 | Q margin=1.1474 | — |
| 10 | service_scan(mgmt) | 4 | 0.50 | Q margin=0.1312 | — |
| 11 | service_scan(db) | 5 | 0.75 | Q margin=2.4474 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=0.8123 | redundant |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=1.002 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=0.1399 | redundant |
| 15 | service_scan(db) | 1 | 0.75 | Q margin=0.2633 | — |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3356 | redundant |
| 17 | host_discovery(db) | 0 | 0.75 | Q margin=1.3324 | redundant |

## ASCII summary

```
Episode: ep_20261209T151433_dqn_s79  strategy=dqn  seed=79  backend=stochastic_fixture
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
   3  service_scan(vpn)         +4h,+4s   0.21   1.00   0.00     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  service_scan(mgmt)        +3h,+3s   0.27   1.00   0.25     42.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +8h,+8s   0.44   1.00   0.25    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  service_scan(server)      +6h,+6s   0.56   1.00   0.50     87.0      26
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=12
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.56   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  subnet_discovery(db)         +3h   0.62   1.00   0.50     28.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  10  service_scan(mgmt)        +2h,+2s   0.67   1.00   0.50     27.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  11  service_scan(db)          +1h,+3s,+1net   0.69   1.00   0.75     37.0      16
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)             +1s   0.69   1.00   0.75      2.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
