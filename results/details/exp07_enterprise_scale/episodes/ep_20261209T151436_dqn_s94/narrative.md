# Episode narrative: ep_20261209T151436_dqn_s94

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 94
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=26.9995 | — |
| 3 | service_scan(vpn) | 6 | 0.00 | Q margin=0.7588 | — |
| 4 | service_scan(mgmt) | 10 | 0.25 | Q margin=4.3208 | — |
| 5 | host_discovery(vpn) | 1 | 0.25 | Q margin=0.0913 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=23.1212 | — |
| 7 | service_scan(user) | 14 | 0.25 | Q margin=5.2338 | — |
| 8 | host_discovery(server) | 4 | 0.50 | Q margin=1.8198 | — |
| 9 | host_discovery(server) | 4 | 0.50 | Q margin=2.6335 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=4.0339 | — |
| 11 | service_scan(server) | 7 | 0.50 | Q margin=1.1499 | — |
| 12 | service_scan(db) | 7 | 0.75 | Q margin=0.0721 | — |
| 13 | subnet_discovery(db) | 1 | 0.75 | Q margin=0.5777 | — |
| 14 | service_scan(vpn) | 1 | 0.75 | Q margin=0.5985 | — |
| 15 | service_scan(db) | 1 | 0.75 | Q margin=0.3831 | — |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.3831 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.3175 | redundant |
| 18 | service_scan(db) | 0 | 0.75 | Q margin=0.2936 | redundant |
| 19 | host_discovery(db) | 0 | 0.75 | Q margin=1.1971 | redundant |

## ASCII summary

```
Episode: ep_20261209T151436_dqn_s94  strategy=dqn  seed=94  backend=stochastic_fixture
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
   3  service_scan(vpn)         +3h,+3s   0.17   1.00   0.00     42.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(mgmt)        +5h,+5s   0.27   1.00   0.25     72.0      34
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   5  host_discovery(vpn)          +1h   0.29   1.00   0.25      9.0      33
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.29   1.00   0.25     68.0      31
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +7h,+7s   0.44   1.00   0.25    102.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   8  host_discovery(server)       +4h   0.52   1.00   0.50     39.0      27
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
   9  host_discovery(server)       +4h   0.60   1.00   0.50     39.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.60   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(server)         +7s   0.60   1.00   0.50     32.0      21
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  12  service_scan(db)          +3h,+3s,+1net   0.67   1.00   0.75     57.0      18
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  13  subnet_discovery(db)         +1h   0.69   1.00   0.75      8.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  14  service_scan(vpn)            +1s   0.69   1.00   0.75      2.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  15  service_scan(db)             +1s   0.69   1.00   0.75      2.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  service_scan(db)               —   0.69   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
