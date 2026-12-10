# Episode narrative: ep_20261209T151437_human_s1

- **Strategy:** human
- **Scenario:** apex_enterprise_v1
- **Seed:** 1
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 12 | 0.00 | — | — |
| 2 | pivot(host02) | 2 | 0.00 | — | — |
| 3 | service_scan(mgmt) | 10 | 0.25 | — | — |
| 4 | service_scan(vpn) | 4 | 0.25 | — | — |
| 5 | pivot(host07) | 2 | 0.25 | — | — |
| 6 | service_scan(server) | 16 | 0.50 | — | — |
| 7 | service_scan(user) | 14 | 0.50 | — | — |
| 8 | pivot(host24) | 1 | 0.50 | — | — |
| 9 | service_scan(db) | 7 | 0.75 | — | — |
| 10 | stop | 0 | 0.75 | — | — |

## ASCII summary

```
Episode: ep_20261209T151437_human_s1  strategy=human  seed=1  backend=stochastic_fixture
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
   3  service_scan(mgmt)        +5h,+5s   0.23   1.00   0.25     72.0      37
      valid_actions=10
      step_outcome: Δcrit=0.25 facts=10
      scan_duration_ms=0
   4  service_scan(vpn)         +2h,+2s   0.27   1.00   0.25     27.0      34
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(host07)              +2net   0.27   1.00   0.25     68.0      32
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
   6  service_scan(server)      +8h,+8s   0.44   1.00   0.50    117.0      29
      valid_actions=16
      step_outcome: Δcrit=0.25 facts=16
      scan_duration_ms=0
   7  service_scan(user)        +7h,+7s   0.58   1.00   0.50    102.0      26
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=14
      scan_duration_ms=0
   8  pivot(host24)              +1net   0.58   1.00   0.50     33.0      24
      valid_actions=17
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(db)          +3h,+3s,+1net   0.65   1.00   0.75     57.0      21
      valid_actions=19
      step_outcome: Δcrit=0.25 facts=7
      scan_duration_ms=0
  10  stop                           —   0.65   1.00   0.75      0.0      21
      valid_actions=22
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.75 steps_after_critical=None

Finished: 10 steps, critical=0.75, service=1.00, reason=stop
```
