# Episode narrative: ep_20261209T151425_dqn_s38

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 38
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=36.0066 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=0.069 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=31.2888 | — |
| 6 | service_scan(user) | 12 | 0.25 | Q margin=4.9739 | — |
| 7 | host_discovery(server) | 8 | 0.50 | Q margin=1.8987 | — |
| 8 | pivot(host24) | 1 | 0.50 | Q margin=5.4209 | — |
| 9 | service_scan(server) | 6 | 0.50 | Q margin=4.3882 | — |
| 10 | host_discovery(db) | 3 | 0.75 | Q margin=0.0118 | — |
| 11 | service_scan(db) | 3 | 0.75 | Q margin=2.8882 | — |
| 12 | service_scan(vpn) | 0 | 0.75 | Q margin=3.0673 | redundant |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=2.4681 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.8552 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=1.4323 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=1.4459 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=1.4332 | redundant |
| 18 | host_discovery(vpn) | 0 | 0.75 | Q margin=0.9026 | redundant |

## ASCII summary

```
Episode: ep_20261209T151425_dqn_s38  strategy=dqn  seed=38  backend=stochastic_fixture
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
   4  service_scan(mgmt)        +5h,+5s   0.31   1.00   0.25     72.0      34
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.31   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +6h,+6s   0.44   1.00   0.25     87.0      29
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   7  host_discovery(server)       +8h   0.60   1.00   0.50     79.0      28
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.60   1.00   0.50     33.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(server)         +6s   0.60   1.00   0.50     27.0      23
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  host_discovery(db)           +3h   0.67   1.00   0.75     29.0      22
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=3
      scan_duration_ms=0
  11  service_scan(db)          +1h,+2s   0.69   1.00   0.75     17.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
  12  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      16
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       7
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(vpn)            —   0.69   1.00   0.75     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
