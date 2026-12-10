# Episode narrative: ep_20261209T151421_dqn_s17

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 17
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=3.9915 | — |
| 3 | pivot(host02) | 2 | 0.00 | Q margin=38.2108 | — |
| 4 | service_scan(vpn) | 4 | 0.00 | Q margin=2.3988 | — |
| 5 | service_scan(mgmt) | 6 | 0.25 | Q margin=2.0562 | — |
| 6 | service_scan(vpn) | 2 | 0.25 | Q margin=1.2844 | — |
| 7 | pivot(host07) | 2 | 0.25 | Q margin=9.5314 | — |
| 8 | service_scan(user) | 12 | 0.25 | Q margin=6.3776 | — |
| 9 | host_discovery(server) | 6 | 0.50 | Q margin=1.369 | — |
| 10 | service_scan(server) | 8 | 0.50 | Q margin=0.8057 | — |
| 11 | host_discovery(mgmt) | 2 | 0.50 | Q margin=3.237 | — |
| 12 | host_discovery(mgmt) | 0 | 0.50 | Q margin=1.5469 | redundant |
| 13 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.7363 | redundant |
| 14 | pivot(host24) | 1 | 0.50 | Q margin=0.1947 | — |
| 15 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.2335 | redundant |
| 16 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.222 | redundant |
| 17 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.222 | redundant |
| 18 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.2617 | redundant |
| 19 | host_discovery(mgmt) | 0 | 0.50 | Q margin=0.2168 | redundant |
| 20 | subnet_discovery(db) | 4 | 0.75 | Q margin=0.3098 | — |
| 21 | service_scan(vpn) | 2 | 0.75 | Q margin=2.5978 | — |
| 22 | service_scan(vpn) | 0 | 0.75 | Q margin=1.6299 | redundant |
| 23 | host_discovery(db) | 0 | 0.75 | Q margin=1.2861 | redundant |

## ASCII summary

```
Episode: ep_20261209T151421_dqn_s17  strategy=dqn  seed=17  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.10   1.00   0.00     72.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.12   1.00   0.00     12.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   3  pivot(host02)              +2net   0.12   1.00   0.00     68.0      37
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   4  service_scan(vpn)         +2h,+2s   0.17   1.00   0.00     27.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  service_scan(mgmt)        +3h,+3s   0.23   1.00   0.25     42.0      31
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
   6  service_scan(vpn)         +1h,+1s   0.25   1.00   0.25     12.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.25   1.00   0.25     68.0      26
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   8  service_scan(user)        +6h,+6s   0.38   1.00   0.25     87.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   9  host_discovery(server)       +6h   0.50   1.00   0.50     59.0      22
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=6
      scan_duration_ms=0
  10  service_scan(server)      +2h,+6s   0.54   1.00   0.50     47.0      19
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
  11  host_discovery(mgmt)         +2h   0.58   1.00   0.50     19.0      18
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  12  host_discovery(mgmt)           —   0.58   1.00   0.50     -3.0      17
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(mgmt)           —   0.58   1.00   0.50     -3.0      16
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  pivot(host24)              +1net   0.58   1.00   0.50     33.0      14
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  15  host_discovery(mgmt)           —   0.58   1.00   0.50     -3.0      13
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  host_discovery(mgmt)           —   0.58   1.00   0.50     -3.0      12
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  host_discovery(mgmt)           —   0.58   1.00   0.50     -3.0      11
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(mgmt)           —   0.58   1.00   0.50     -3.0      10
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(mgmt)           —   0.58   1.00   0.50     -3.0       9
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  subnet_discovery(db)         +4h   0.67   1.00   0.75     38.0       7
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=4
      scan_duration_ms=0
  21  service_scan(vpn)         +1h,+1s   0.69   1.00   0.75     12.0       4
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  22  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       1
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  23  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 23 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
