# Episode narrative: ep_20261209T151429_dqn_s59

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 59
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 4 | 0.00 | Q margin=5.4074 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 6 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 8 | 0.25 | Q margin=7.4971 | — |
| 6 | host_discovery(vpn) | 1 | 0.25 | Q margin=0.1204 | — |
| 7 | pivot(host07) | 2 | 0.25 | Q margin=25.8983 | — |
| 8 | service_scan(user) | 14 | 0.25 | Q margin=4.7663 | — |
| 9 | host_discovery(server) | 8 | 0.50 | Q margin=2.2751 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=11.8363 | — |
| 11 | service_scan(db) | 9 | 0.75 | Q margin=4.4143 | — |
| 12 | service_scan(vpn) | 1 | 0.75 | Q margin=4.4301 | — |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=4.2207 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=4.4321 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=4.2069 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=3.9165 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=3.0822 | redundant |
| 18 | host_discovery(db) | 0 | 0.75 | Q margin=0.0654 | redundant |

## ASCII summary

```
Episode: ep_20261209T151429_dqn_s59  strategy=dqn  seed=59  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.08   1.00   0.00     57.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s   0.12   1.00   0.00     27.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   4  service_scan(vpn)         +3h,+3s   0.19   1.00   0.00     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  service_scan(mgmt)        +4h,+4s   0.27   1.00   0.25     57.0      31
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   6  host_discovery(vpn)          +1h   0.29   1.00   0.25      9.0      30
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.29   1.00   0.25     68.0      28
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   8  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   9  host_discovery(server)       +8h   0.60   1.00   0.50     79.0      24
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.60   1.00   0.50     33.0      22
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(db)          +4h,+4s,+1net   0.69   1.00   0.75     72.0      19
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  12  service_scan(vpn)            +1s   0.69   1.00   0.75      2.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.69   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
