# Episode narrative: ep_20261209T151430_dqn_s60

- **Strategy:** dqn
- **Scenario:** apex_enterprise_v1
- **Seed:** 60
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=9.7659 | — |
| 2 | pivot(host02) | 2 | 0.00 | Q margin=26.9995 | — |
| 3 | service_scan(vpn) | 8 | 0.00 | Q margin=0.7588 | — |
| 4 | service_scan(mgmt) | 0 | 0.00 | Q margin=2.8886 | redundant |
| 5 | service_scan(mgmt) | 10 | 0.25 | Q margin=2.6281 | — |
| 6 | pivot(host07) | 2 | 0.25 | Q margin=29.3511 | — |
| 7 | service_scan(user) | 16 | 0.25 | Q margin=5.2144 | — |
| 8 | host_discovery(server) | 6 | 0.25 | Q margin=2.3173 | — |
| 9 | service_scan(server) | 10 | 0.50 | Q margin=0.0562 | — |
| 10 | pivot(host24) | 1 | 0.50 | Q margin=13.0663 | — |
| 11 | service_scan(db) | 9 | 0.75 | Q margin=0.6268 | — |
| 12 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.1577 | redundant |
| 13 | service_scan(mgmt) | 0 | 0.75 | Q margin=0.7734 | redundant |
| 14 | service_scan(db) | 0 | 0.75 | Q margin=0.3013 | redundant |
| 15 | service_scan(db) | 0 | 0.75 | Q margin=0.4171 | redundant |
| 16 | service_scan(db) | 0 | 0.75 | Q margin=0.385 | redundant |
| 17 | subnet_discovery(db) | 0 | 0.75 | Q margin=0.5054 | redundant |

## ASCII summary

```
Episode: ep_20261209T151430_dqn_s60  strategy=dqn  seed=60  backend=stochastic_fixture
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
   3  service_scan(vpn)         +4h,+4s   0.19   1.00   0.00     57.0      37
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  service_scan(mgmt)             —   0.19   1.00   0.00     -5.0      34
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  service_scan(mgmt)        +5h,+5s   0.29   1.00   0.25     72.0      31
      valid_actions=11
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   6  pivot(host07)              +2net   0.29   1.00   0.25     68.0      29
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   7  service_scan(user)        +8h,+8s   0.46   1.00   0.25    117.0      26
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=16
      scan_duration_ms=0
   8  host_discovery(server)       +6h   0.58   1.00   0.25     59.0      25
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  service_scan(server)      +2h,+8s   0.62   1.00   0.50     57.0      22
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
  10  pivot(host24)              +1net   0.62   1.00   0.50     33.0      20
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(db)          +4h,+4s,+1net   0.71   1.00   0.75     72.0      17
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=9
      scan_duration_ms=0
  12  service_scan(mgmt)             —   0.71   1.00   0.75     -5.0      14
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  service_scan(mgmt)             —   0.71   1.00   0.75     -5.0      11
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  service_scan(db)               —   0.71   1.00   0.75     -5.0       8
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  service_scan(db)               —   0.71   1.00   0.75     -5.0       5
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  service_scan(db)               —   0.71   1.00   0.75     -5.0       2
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  subnet_discovery(db)           —   0.71   1.00   0.75     -4.0       0
      valid_actions=15
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 17 steps, critical=0.75, service=1.00, reason=budget_exhausted
```
