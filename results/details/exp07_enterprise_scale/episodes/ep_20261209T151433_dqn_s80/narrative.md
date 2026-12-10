# Episode narrative: ep_20261209T151433_dqn_s80

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 80
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=31.6835 | — |
| 3 | service_scan(vpn) | 2 | 0.00 | Q margin=1.0303 | — |
| 4 | service_scan(vpn) | 6 | 0.00 | Q margin=0.0872 | — |
| 5 | service_scan(mgmt) | 8 | 0.25 | Q margin=1.74 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=23.1933 | — |
| 7 | service_scan(user) | 0 | 0.25 | Q margin=4.6364 | redundant |
| 8 | service_scan(user) | 0 | 0.25 | Q margin=4.9251 | redundant |
| 9 | service_scan(user) | 16 | 0.25 | Q margin=4.7662 | — |
| 10 | host_discovery(server) | 7 | 0.25 | Q margin=2.2242 | — |
| 11 | pivot(host24) | 1 | 0.25 | Q margin=1.2131 | — |
| 12 | service_scan(server) | 0 | 0.25 | Q margin=5.1998 | redundant |
| 13 | service_scan(server) | 5 | 0.50 | Q margin=5.6128 | — |
| 14 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.6281 | — |
| 15 | service_scan(db) | 5 | 0.75 | Q margin=0.1755 | — |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=2.2735 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=2.6001 | redundant |

## ASCII summary

```
Episode: ep_20261209T151433_dqn_s80  strategy=dqn  seed=80  backend=stochastic_fixture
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
   3  service_scan(vpn)         +1h,+1s   0.12   1.00   0.00     12.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  service_scan(vpn)         +3h,+3s   0.19   1.00   0.00     42.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  service_scan(mgmt)        +4h,+4s   0.27   1.00   0.25     57.0      31
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.27   1.00   0.25     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)             —   0.27   1.00   0.25     -5.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(user)             —   0.27   1.00   0.25     -5.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(user)        +8h,+8s   0.44   1.00   0.25    117.0      20
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
  10  host_discovery(server)       +7h   0.58   1.00   0.25     69.0      19
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
  11  pivot(host24)              +1net   0.58   1.00   0.25     33.0      17
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  12  service_scan(server)           —   0.58   1.00   0.25     -5.0      14
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(server)      +1h,+4s   0.60   1.00   0.50     27.0      11
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  14  subnet_discovery(db)         +4h   0.69   1.00   0.75     38.0       9
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  15  service_scan(db)          +4s,+1net   0.69   1.00   0.75     32.0       6
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       3
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       0
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
