# Episode narrative: ep_20261209T151434_dqn_s87

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 87
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 8 | 0.00 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.00 | Q margin=31.6904 | — |
| 6 | service_scan(user) | 14 | 0.00 | Q margin=5.063 | — |
| 7 | host_discovery(server) | 7 | 0.25 | Q margin=2.0139 | — |
| 8 | pivot(host24) | 1 | 0.25 | Q margin=4.8448 | — |
| 9 | service_scan(server) | 6 | 0.25 | Q margin=3.6623 | — |
| 10 | subnet_discovery(db) | 3 | 0.50 | Q margin=0.9835 | — |
| 11 | service_scan(vpn) | 0 | 0.50 | Q margin=0.3684 | redundant |
| 12 | service_scan(vpn) | 0 | 0.50 | Q margin=1.4632 | redundant |
| 13 | service_scan(vpn) | 0 | 0.50 | Q margin=3.038 | redundant |
| 14 | service_scan(vpn) | 0 | 0.50 | Q margin=3.0159 | redundant |
| 15 | service_scan(vpn) | 0 | 0.50 | Q margin=2.7552 | redundant |
| 16 | service_scan(vpn) | 0 | 0.50 | Q margin=2.7093 | redundant |
| 17 | service_scan(vpn) | 0 | 0.50 | Q margin=2.1973 | redundant |

## ASCII summary

```
Episode: ep_20261209T151434_dqn_s87  strategy=dqn  seed=87  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +4h,+4s   0.29   1.00   0.00     57.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.29   1.00   0.00     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +7h,+7s   0.44   1.00   0.00    102.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   7  host_discovery(server)       +7h   0.58   1.00   0.25     69.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.25     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)      +1h,+5s   0.60   1.00   0.25     32.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  subnet_discovery(db)         +3h   0.67   1.00   0.50     28.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  11  service_scan(vpn)              —   0.67   1.00   0.50     -5.0      18
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.67   1.00   0.50     -5.0      15
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.67   1.00   0.50     -5.0      12
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.67   1.00   0.50     -5.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.50     -5.0       6
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.67   1.00   0.50     -5.0       3
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.67   1.00   0.50     -5.0       0
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.50, service=1.00, reason=budget_exhausted
```
