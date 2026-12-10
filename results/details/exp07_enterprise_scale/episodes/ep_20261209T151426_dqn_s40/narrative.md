# Episode narrative: ep_20261209T151426_dqn_s40

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 40
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=20.7857 | — |
| 3 | service_scan(mgmt) | 8 | 0.25 | Q margin=0.4549 | — |
| 4 | host_discovery(vpn) | 3 | 0.25 | Q margin=0.4258 | — |
| 5 | host_discovery(vpn) | 1 | 0.25 | Q margin=1.484 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=17.5834 | — |
| 7 | service_scan(user) | 16 | 0.25 | Q margin=5.9012 | — |
| 8 | host_discovery(server) | 8 | 0.50 | Q margin=0.9222 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=12.5721 | — |
| 10 | service_scan(db) | 5 | 0.75 | Q margin=2.0663 | — |
| 11 | service_scan(vpn) | 4 | 0.75 | Q margin=1.4718 | — |
| 12 | subnet_discovery(db) | 2 | 0.75 | Q margin=0.2912 | — |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=1.2131 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.2045 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=1.369 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=0.8019 | redundant |
| 17 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.0171 | — |
| 18 | service_scan(vpn) | 0 | 0.75 | Q margin=3.2556 | redundant |
| 19 | host_discovery(db) | 0 | 0.75 | Q margin=1.1742 | redundant |

## ASCII summary

```
Episode: ep_20261209T151426_dqn_s40  strategy=dqn  seed=40  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.08   1.00   0.00     57.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(host02)              +2net   0.08   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(mgmt)        +4h,+4s   0.17   1.00   0.25     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   4  host_discovery(vpn)          +3h   0.23   1.00   0.25     29.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  host_discovery(vpn)          +1h   0.25   1.00   0.25      9.0      35
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.25   1.00   0.25     68.0      33
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +8h,+8s   0.42   1.00   0.25    117.0      30
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   8  host_discovery(server)       +8h   0.58   1.00   0.50     79.0      29
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.58   1.00   0.50     33.0      27
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(db)          +2h,+2s,+1net   0.62   1.00   0.75     42.0      24
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=5
      scan_duration_ms=0
  11  service_scan(vpn)            +4s   0.62   1.00   0.75     17.0      21
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  12  subnet_discovery(db)         +2h   0.67   1.00   0.75     18.0      19
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(mgmt)        +1h,+1s   0.69   1.00   0.75     12.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  18  service_scan(vpn)              —   0.69   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 19 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
