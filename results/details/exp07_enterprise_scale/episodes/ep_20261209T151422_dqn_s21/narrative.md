# Episode narrative: ep_20261209T151422_dqn_s21

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 21
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=24.2361 | — |
| 6 | service_scan(user) | 14 | 0.25 | Q margin=2.8101 | — |
| 7 | host_discovery(server) | 7 | 0.50 | Q margin=0.0236 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=5.5407 | — |
| 9 | service_scan(db) | 4 | 0.50 | Q margin=0.2085 | — |
| 10 | service_scan(db) | 5 | 0.75 | Q margin=1.3331 | — |
| 11 | service_scan(mgmt) | 2 | 0.75 | Q margin=5.6608 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=4.8779 | redundant |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=4.7829 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=4.5153 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=4.4885 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=4.6159 | redundant |
| 17 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=4.3836 | redundant |

## ASCII summary

```
Episode: ep_20261209T151422_dqn_s21  strategy=dqn  seed=21  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +4h,+4s   0.29   1.00   0.25     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.29   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.58   1.00   0.50     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(db)          +2h,+2s   0.62   1.00   0.50     27.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(db)          +2h,+2s,+1net   0.67   1.00   0.75     42.0      20
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  11  service_scan(mgmt)        +1h,+1s   0.69   1.00   0.75     12.0      17
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(vpn)          —   0.69   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
