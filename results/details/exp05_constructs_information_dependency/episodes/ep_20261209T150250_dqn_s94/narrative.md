# Episode narrative: ep_20261209T150250_dqn_s94

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 94
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=3.785 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=8.0392 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=3.6689 | — |
| 5 | service_scan(secure) | 8 | 1.00 | Q margin=2.1468 | — |
| 6 | host_discovery(corp) | 1 | 1.00 | Q margin=0.1356 | — |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.6651 | redundant |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.7149 | redundant |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.8459 | redundant |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.9916 | redundant |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.8226 | redundant |
| 12 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.5337 | redundant |
| 13 | stop | 0 | 1.00 | Q margin=0.4318 | — |

## ASCII summary

```
Episode: ep_20261209T150250_dqn_s94  strategy=dqn  seed=94  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s,+1net   0.25   0.25   0.00     72.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   2  service_scan(corp)        +3h,+3s,+1net   0.44   0.44   0.00     57.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   3  service_scan(ops)         +4h,+4s   0.69   0.69   0.00     57.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      19
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(secure)      +4h,+4s   0.94   0.94   1.00     57.0      16 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   6  host_discovery(corp)         +1h   1.00   0.94   1.00      9.0      15
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  host_discovery(dmz)            —   1.00   0.94   1.00     -3.0      14
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.94   1.00     -3.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.94   1.00     -3.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.94   1.00     -3.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   1.00   0.94   1.00     -3.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   1.00   0.94   1.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  stop                           —   1.00   0.94   1.00      0.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=8

Finished: 13 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 5
```
