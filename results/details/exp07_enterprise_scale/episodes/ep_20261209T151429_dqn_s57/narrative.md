# Episode narrative: ep_20261209T151429_dqn_s57

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 57
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=19.697 | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | Q margin=0.7334 | — |
| 4 | host_discovery(vpn) | 4 | 0.25 | Q margin=1.0336 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=18.0981 | — |
| 6 | service_scan(user) | 16 | 0.25 | Q margin=4.6897 | — |
| 7 | host_discovery(server) | 5 | 0.25 | Q margin=1.0631 | — |
| 8 | service_scan(server) | 10 | 0.50 | Q margin=5.5123 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=4.2877 | — |
| 10 | service_scan(db) | 9 | 0.75 | Q margin=1.0679 | — |
| 11 | service_scan(vpn) | 4 | 0.75 | Q margin=1.553 | — |
| 12 | service_scan(mgmt) | 0 | 0.75 | Q margin=3.9726 | redundant |
| 13 | service_scan(mgmt) | 0 | 0.75 | Q margin=3.3429 | redundant |
| 14 | service_scan(mgmt) | 0 | 0.75 | Q margin=1.9199 | redundant |
| 15 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.9163 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.4922 | redundant |
| 17 | service_scan(db) | 0 | 0.75 | Q margin=0.9417 | redundant |
| 18 | host_discovery(db) | 0 | 0.75 | Q margin=1.0932 | redundant |

## ASCII summary

```
Episode: ep_20261209T151429_dqn_s57  strategy=dqn  seed=57  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.08   1.00   0.00     57.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=1
   2  pivot(host02)              +2net   0.08   1.00   0.00     68.0      40
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   3  service_scan(mgmt)        +5h,+5s   0.19   1.00   0.25     72.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   4  host_discovery(vpn)          +4h   0.27   1.00   0.25     39.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(user)        +8h,+8s   0.44   1.00   0.25    117.0      31
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   7  host_discovery(server)       +5h   0.54   1.00   0.25     49.0      30
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   8  service_scan(server)      +3h,+7s   0.60   1.00   0.50     62.0      27
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.60   1.00   0.50     33.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(db)          +4h,+4s,+1net   0.69   1.00   0.75     72.0      22
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  11  service_scan(vpn)            +4s   0.69   1.00   0.75     17.0      19
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  12  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0      16
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(mgmt)             —   0.69   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.69   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(db)               —   0.69   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)             —   0.69   1.00   0.75     -3.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
