# Episode narrative: ep_20261209T151434_dqn_s84

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 84
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=20.7857 | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | Q margin=0.4549 | — |
| 4 | host_discovery(vpn) | 3 | 0.25 | Q margin=1.0336 | — |
| 5 | pivot(host07) | 2 | 0.25 | Q margin=16.8614 | — |
| 6 | service_scan(vpn) | 5 | 0.25 | Q margin=0.2697 | — |
| 7 | service_scan(user) | 16 | 0.25 | Q margin=5.9344 | — |
| 8 | host_discovery(server) | 8 | 0.50 | Q margin=1.9585 | — |
| 9 | pivot(host24) | 1 | 0.50 | Q margin=2.6258 | — |
| 10 | service_scan(server) | 5 | 0.50 | Q margin=3.8887 | — |
| 11 | service_scan(db) | 0 | 0.50 | Q margin=0.5021 | redundant |
| 12 | service_scan(db) | 7 | 0.75 | Q margin=0.8682 | — |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=1.4323 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=1.5387 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=1.7046 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=1.396 | redundant |
| 17 | service_scan(vpn) | 0 | 0.75 | Q margin=0.9797 | redundant |
| 18 | host_discovery(db) | 1 | 0.75 | Q margin=0.9055 | — |

## ASCII summary

```
Episode: ep_20261209T151434_dqn_s84  strategy=dqn  seed=84  backend=stochastic_fixture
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
   3  service_scan(mgmt)        +5h,+5s   0.19   1.00   0.25     72.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   4  host_discovery(vpn)          +3h   0.25   1.00   0.25     29.0      36
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.25   1.00   0.25     68.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(vpn)         +1h,+4s   0.27   1.00   0.25     27.0      31
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   7  service_scan(user)        +8h,+8s   0.44   1.00   0.25    117.0      28
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   8  host_discovery(server)       +8h   0.60   1.00   0.50     79.0      27
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   9  pivot(host24)              +1net   0.60   1.00   0.50     33.0      25
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(server)         +5s   0.60   1.00   0.50     22.0      22
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  11  service_scan(db)               —   0.60   1.00   0.50     -5.0      19
      valid_actions=19
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  service_scan(db)          +3h,+3s,+1net   0.67   1.00   0.75     57.0      16
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  13  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      13
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(vpn)              —   0.67   1.00   0.75     -5.0      10
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       7
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       4
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  service_scan(vpn)              —   0.67   1.00   0.75     -5.0       1
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(db)           +1h   0.69   1.00   0.75      9.0       0
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0

Finished: 18 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
