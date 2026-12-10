# Episode narrative: ep_20261209T151423_dqn_s27

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 27
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=3.9915 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=3.7583 | — |
| 4 | pivot(host02) | 2 | 0.00 | Q margin=40.3557 | — |
| 5 | service_scan(vpn) | 8 | 0.00 | Q margin=2.3988 | — |
| 6 | service_scan(mgmt) | 8 | 0.25 | Q margin=1.0108 | — |
| 7 | pivot(host07) | 2 | 0.25 | Q margin=27.4478 | — |
| 8 | service_scan(user) | 12 | 0.25 | Q margin=3.7036 | — |
| 9 | host_discovery(server) | 8 | 0.50 | Q margin=2.0619 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=5.7835 | — |
| 11 | service_scan(db) | 9 | 0.75 | Q margin=1.2668 | — |
| 12 | service_scan(mgmt) | 2 | 0.75 | Q margin=0.9179 | — |
| 13 | service_scan(vpn) | 0 | 0.75 | Q margin=4.4945 | redundant |
| 14 | service_scan(vpn) | 0 | 0.75 | Q margin=4.4856 | redundant |
| 15 | service_scan(vpn) | 0 | 0.75 | Q margin=4.6159 | redundant |
| 16 | service_scan(vpn) | 0 | 0.75 | Q margin=4.6159 | redundant |
| 17 | subnet_discovery(vpn) | 0 | 0.75 | Q margin=3.9998 | redundant |

## ASCII summary

```
Episode: ep_20261209T151423_dqn_s27  strategy=dqn  seed=27  backend=stochastic_fixture
Scenario: apex_enterprise_v1  sha256=8408e4620260…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.10   1.00   0.00     72.0      42
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.10   1.00   0.00     -5.0      39
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+1s   0.12   1.00   0.00     12.0      36
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  pivot(host02)              +2net   0.12   1.00   0.00     68.0      34
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
   5  service_scan(vpn)         +4h,+4s   0.21   1.00   0.00     57.0      31
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   6  service_scan(mgmt)        +4h,+4s   0.29   1.00   0.25     57.0      28
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
   7  pivot(host07)              +2net   0.29   1.00   0.25     68.0      26
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   8  service_scan(user)        +6h,+6s   0.42   1.00   0.25     87.0      23
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   9  host_discovery(server)       +8h   0.58   1.00   0.50     79.0      22
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=8
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.58   1.00   0.50     33.0      20
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(db)          +4h,+4s,+1net   0.67   1.00   0.75     72.0      17
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  12  service_scan(mgmt)        +1h,+1s   0.69   1.00   0.75     12.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=2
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
